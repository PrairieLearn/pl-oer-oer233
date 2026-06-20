from __future__ import division
import os
import re
import functools
from utils import proxy, file_paths

COMPILE_CMD = [
    'clang',
    '-Wall',
    '-g',
    '-O2',
    '-std=c99',
    '-fno-unroll-loops',
    '-ffast-math',
    '-fno-inline',
]

OUTPUT_RE = re.compile(r't\d took (\d+.?\d*) giga cycles and the result is: (\d+.?\d*)')


def parse_output(output):
    match = OUTPUT_RE.match(output)
    if not match:
        return None

    groups = [float(each) for each in match.groups()]
    if len(groups) == 2:
        return groups

    return None


DEP_RE = re.compile(r'^\s*//\s*(.*)\s*$')


def check_dependency_line(filename, expected):
    with open(filename) as f:
        for line in f:
            match = DEP_RE.match(line)
            if not match:
                continue

            group = match.group(1).strip()
            if not group:
                continue

            return set(group.replace(' ', '').split(',')) == set(expected)

    return False


def check_vectorized(text):
    return 'vectorized loop' in text


# Memoize this so that we build each of the solutions once.
@functools.lru_cache(maxsize=None)
def compile_scalar(files_directory, test_name):
    ours = file_paths.get_file_path(files_directory)
    bin_path = ours(test_name + '-scalar')

    # Doing a check like this would normally mean a race condition,
    # however this lab's grader needs to be run single-threaded anyway.
    if os.path.isfile(bin_path):
        return bin_path

    compile_command = COMPILE_CMD + [
        '-fno-vectorize',
        '-DSCALAR',
        ours(test_name + '-main.c'),
        '-o', bin_path,
    ]

    compile_process = proxy.execute(compile_command)
    if compile_process['returncode'] != 0:
        raise Exception(compile_process)

    return bin_path


def run_scalar(files_directory, test_name):
    bin_path = compile_scalar(files_directory, test_name)
    proc = proxy.execute([bin_path], stdout=proxy.PIPE, timeout=15)
    return parse_output(proc['stdout'])


def compile_student(ours, theirs, test_name, bin_path):
    compile_command = COMPILE_CMD + [
        "-Rpass=loop-vectorize",
        '-Rpass-missed=loop-vectorize',
        '-Rpass-analysis=loop-vectorize',
        ours(test_name + '-main.c'),
        theirs(test_name + '.c'),
        '-o', bin_path,
    ]

    # For some mysterious reason, Clang refuses to print when it vectorizes
    # if the output is a proxy.PIPE. Run it through bash to trick Clang.
    fix_command = [
        'bash',
        '-c',
        ' '.join(compile_command),
    ]

    # print(' '.join(fix_command));

    return proxy.execute(fix_command, stdout=proxy.PIPE, stderr=proxy.PIPE)


def test_vectorizable(config, netid, assignment_directory, test_name, speedup, tolerance=.00001):
    grader_messages = config['grader_messages']
    files_directory = os.path.join(config['config_directory'])
    ours = file_paths.get_file_path(files_directory)
    theirs = file_paths.get_file_path(assignment_directory)

    def fail_msg(x): return grader_messages['failed_test'].format(test_name=test_name + ' - ' + x)

    # compile student code
    # on fail, just fail
    # read stderr, fail if no vectorization mesage
    # compile and run solution
    # check values
    # check speedup

    bin_path = theirs(test_name)

    compile_proc = compile_student(ours, theirs, test_name, bin_path)

    if compile_proc['returncode'] != 0:
        return 0, fail_msg('Failed to compile. \n' + compile_proc['stderr'])

    if not check_vectorized(compile_proc['stderr']):
        return 0, fail_msg('Code was not vectorized.')

    vector_proc = proxy.execute([bin_path], stdout=proxy.PIPE, timeout=15)

    if vector_proc['returncode'] != 0:
        return 0, fail_msg('Failed to execute.')

    if vector_proc['timed_out']:
        return 0, fail_msg('Timed out.')

    vector_output = vector_proc['stdout']
    vector_nums = parse_output(vector_output)

    if not vector_nums:
        return 0, fail_msg('Could not find output message.')

    vector_cycles, vector_value = vector_nums
    scalar_cycles, scalar_value = run_scalar(files_directory, test_name)

    message = "Scalar: " + str(scalar_cycles) + ' giga cycles\nVector: ' + str(vector_cycles) + " giga cycles\n"

    if abs(scalar_value - vector_value) > tolerance:
        return 0, fail_msg('Result not accurate.')

    if (test_name == "t1"):
        # print("bypassing for t1")
        return 1, grader_messages['passed_test'].format(test_name=test_name + '\n' + message)

    if abs(scalar_cycles / vector_cycles) < speedup:
        return 0, fail_msg('Did not achieve required speedup.'  + '\n' + message)

    return 1, grader_messages['passed_test'].format(test_name=test_name  + '\n' + message)



def test_non_vectorizable(config, netid, assignment_directory, test_name, dependencies, speedup, tolerance=.00001):
    grader_messages = config['grader_messages']
    files_directory = os.path.join(config['config_directory'])
    ours = file_paths.get_file_path(files_directory)
    theirs = file_paths.get_file_path(assignment_directory)

    def fail_msg(x): return grader_messages['failed_test'].format(test_name=test_name + ' - ' + x)

    # check file first for dependencies, accept if OK
    # compile student code
    # on fail, just fail
    # read stderr, fail if no vectorization
    # compile and run solution
    # check values
    # check speedup
    # if good, print a special message

    bin_path = theirs(test_name)

    if check_dependency_line(theirs(test_name + '.c'), dependencies):
        return 1, grader_messages['passed_test'].format(test_name=test_name)

    compile_proc = compile_student(ours, theirs, test_name, bin_path)

    if compile_proc['returncode'] != 0:
        return 0, fail_msg('Failed to compile.')

    if not check_vectorized(compile_proc['stderr']):
        return 0, fail_msg('No dependencies were specified, or were not given in the format specified by the handout or incorrect dependencies specified.')

    vector_proc = proxy.execute([bin_path], stdout=proxy.PIPE, timeout=15)

    if vector_proc['returncode'] != 0:
        return 0, fail_msg('Failed to execute.')

    if vector_proc['timed_out']:
        return 0, fail_msg('Timed out.')

    vector_output = vector_proc['stdout']
    vector_nums = parse_output(vector_output)

    if not vector_nums:
        return 0, fail_msg('Could not find output message.')

    vector_cycles, vector_value = vector_nums
    scalar_cycles, scalar_value = run_scalar(files_directory, test_name)

    if abs(scalar_value - vector_value) > tolerance:
        return 0, fail_msg('Result not accurate.')

    if abs(scalar_cycles / vector_cycles) < speedup:
        return 0, fail_msg('Did not achieve required speedup.')

    return 1, grader_messages['passed_test'].format(test_name=test_name + ' (vectorizing this code was not expected)')


def grade(config, netid, assignment_directory, target):
    vec = functools.partial(test_vectorizable, config, netid, assignment_directory)
    no_vec = functools.partial(test_non_vectorizable, config, netid, assignment_directory)

    if target == 't1':
        tests = [ functools.partial(vec, 't1', 1.7) ]
    elif target == 't2':
        tests = [ functools.partial(vec, 't2', 2.5) ] # Original = 3.5
    elif target == 't3':
        tests = [ functools.partial(no_vec, 't3', ['A'], 3.5) ]
    elif target == 't4':
        tests = [ functools.partial(vec, 't4', 4) ]
    elif target == 't5':
        tests = [ functools.partial(vec, 't5', 2.5) ] # Original = 3.5
    elif target == 't6':
        tests = [ functools.partial(no_vec, 't6', ['A', 'D'], 1.7) ]

    score = 0.0
    message = ''

    for test in tests:
        s, m = test()
        score += s
        message += m

    return score / len(tests), message
