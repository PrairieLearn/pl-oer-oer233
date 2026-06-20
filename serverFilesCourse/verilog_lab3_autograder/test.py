from __future__ import division
import os
import string
import numpy as np
import numpy.lib.recfunctions as rfn
from io import BytesIO
from subprocess import Popen, PIPE, TimeoutExpired

class Test(object):

    """A Verilog test case"""

    def __init__(self, name, description, testbench, points,
                 test_files=[], student_files=[], extra_credit=False):
        """
        Initialize the test case.

        :param name: the test name
        :param points: the number of points for the test
        :param test_files: the test files to use; optional since it can
                           also be augmented by the containing
                           :class:`TestCollection`
        :param student_files: the student files to use; optional since
                              it can also be augmented by the containing
                              :class:`TestCollection`

        Both `test_files` and `student_files` should just contain file
        names; they'll be combined in the :meth:`run` method with
        `files_directory` and `assignment_directory`, respectively, to
        get complete paths.

        The files directory should contain a copy of all the test
        files and student files, as well as a verilog test bench named
        "{name}_tb.v", with spaces replaced with underscores and text
        lowercased.

        Since there are lots of arguments, we recommend explicitly
        naming arguments when constructing, and in the following order::

        Test(
            name='stuff',
            test_files=[optional],
            student_files=[optional],
            points=42,
            extra_credit=[False],
        )
        """
        self.name = name
        self.description = description
        self.executable_name = testbench[:testbench.find('.')] + '_exe'

        # copying these two lists to guard against multiple mutations
        self.test_files = list(test_files) + [testbench]
        self.student_files = list(student_files)
        self.solution_files = []

        self.points = points
        self.extra_credit = extra_credit

    def get_gold_output(self):
        """
        Compile and execute the test's test bench with the
        solution. This will allow us to compare with the student's
        output.

        :param files_directory: where to find the files, including
        solution and test bench
        :param assignment_directory: we need this to store the
        compiled executable to avoid race conditions
        """
        compile_result = self.compile(self.solution_files)

        if compile_result["returncode"] != 0:
            print(compile_result)
            raise RuntimeError("Solution failed to compile. Check your solution code.")

        execution_result = runProcess(['./'+self.executable_name], timeout=8)
        os.remove(self.executable_name)

        if execution_result["returncode"] != 0:
            raise RuntimeError("Solution failed to run. Check your solution code.")

        return execution_result["stdout"]

    def to_structured_array(self, output):
        """
        Convert a CSV string output from running a verilog executable
        into a numpy array, while converting zs and xs into 0s.

        :param output: input as CSV string
        """
        lines = [l for l in output.splitlines() if '$finish called' not in l]
        output = '\n'.join(lines)
    
        s = BytesIO(output.encode())
        result = np.genfromtxt(s, dtype="<f8", delimiter=",", names=True)
        for col in result.dtype.names:
            result[col] = np.nan_to_num(result[col])

        return result

    def compile(self, files):
        """
        Compile the concatenation of test files and student files to
        self.executable_name.

        :param files_directory: where to find test files
        :param assignment_directory: where to find files to be tested
        :returns: proxy object with information about the success of
        the compilation

        """
        compile_command = ["iverilog", "-o", self.executable_name]
        compile_command += self.test_files + files

        compile_result = runProcess(compile_command, timeout=8)

        return compile_result

    def run(self):
        """
        Run the test case.

        :param files_directory: where to find test files
        :param assignment_directory: where to find student files
        :param grader_messages: the grader messages to use
        :returns: a tuple (score, message)
        """
        test_result = {
          'name': self.name,
          'description': self.description,
          'max_points': self.points
        }

        message = ""

        gold_output = self.get_gold_output()

        compile_result = self.compile(self.student_files)

        if compile_result["returncode"] != 0:
            test_result['points'] = 0
            test_result['status'] = 'Compilation Failed'
            test_result['message'] = compile_result['stderr']
            return test_result

        execution_result = runProcess(['./'+self.executable_name], timeout=8)

        if execution_result["returncode"] != 0:
            if execution_result["timed_out"]:
                test_result['status'] = 'Timed out'
            else:
                test_result['status'] = 'Runtime Error'
            test_result['points'] = 0
            test_result['message'] = compile_result['stderr']
            return test_result

        student_output = execution_result["stdout"]

        score, messages = self.compare(self.to_structured_array(gold_output),
                                       self.to_structured_array(student_output))

        if score == 0:
            test_result['status'] = 'Test Failed'
            test_result['message'] = 'You may use the test description to replicate the test results locally.'
        elif score != 1.0:
            test_result['status'] = 'Partially Correct'
            test_result['message'] = 'You may use the test description to replicate the test results locally.'
        else:
            test_result['status'] = 'Test Passed'
            test_result['message'] = ''

        test_result['points'] = score * self.points
        return test_result

    def compare(self, student_output, gold_output):
        raise NotImplementedError

class SequentialTest(Test):
    """
    For sequential verilog.
    """
    def __init__(self, name, description, testbench, points,
                 test_files=[], student_files=[], extra_credit=False):
        super(SequentialTest, self).__init__(name,
                                             description,
                                             testbench,
                                             points,
                                             test_files,
                                             student_files,
                                             extra_credit)

    def calculate_relevance(self, gold, student):
        """
        Calculate the number of true positives, false positives, false
        negatives, and true negatives between a gold array and a
        student array.

        :param gold: numpy array, composed of 1s and 0s representing the correct output
        :param student: numpy array, composed of 1s and 0s, representing the student output
        """
        if any([i != 0 and i != 1 for i in gold]):
            gold, student = self.binarize(gold, student)

        tp = np.sum(np.logical_and(gold == student, gold))
        fp = np.sum(np.logical_and(gold != student, np.logical_not(gold)))
        fn = np.sum(np.logical_and(gold != student, gold))
        assert fn == np.sum(gold) - tp
        tn = np.sum(np.logical_and(gold == student, np.logical_not(gold)))
        return tp, fp, fn, tn

    def binarize(self, gold, student):
        """Binarize outputs for things that aren't binary, such as GCD out comparisons.

        :param gold: numpy array, composed of numbers representing the correct output
        :param student: numpy array, composed of numbers, representing the student output

        Basically, the student array is converted to 1s and 0s. Their
        0s will remain 0s, but their other numbers will also be
        converted to 0 to force an incorrect classification if it does
        not equal the ground truth.

        After this, we convert the ground truth to 0s where it is 0,
        and to 1 when it is not 0. Thus, we'll end up measuring when
        the student output matches up, and discount when the output
        does not match up.

        """
        student = [0 if student[i] == 0 else int(student[i] == gold[i])
                   for i in range(len(student))]
        gold = [0 if i == 0 else 1 for i in gold]
        return gold, student

    def compare(self, gold_output, student_output):
        """
        Calculate precision, recall, and specificity, if possible, and
        multiply the minimum of the three with the point value of the
        test.

        :param gold_output: structured array representing correct wire values
        :param student_output: structured array representing student wire values
        """
        output = np.ma.masked_array(rfn.join_by("time",
                                                gold_output,
                                                student_output,
                                                jointype="leftouter")).filled(0)

        columns = [name for name in output.dtype.names if name != "time"]

        messages = ""

        tp_total = 0
        fp_total = 0
        fn_total = 0
        tn_total = 0

        for (gold_column, student_column) in zip(columns[0::2], columns[1::2]):
            current_name = gold_column[0:-1]
            tp, fp, fn, tn = self.calculate_relevance(output[gold_column],
                                                      output[student_column])
            p = np.sum([0 if i ==0 else 1 for i in output[gold_column]])

            if p != 0:
                messages += "\t\t*{dim} correctly detected on {num} cycles.\n".format(dim=current_name,
                                                                                      num=int(tp))

            if tp != p:
                messages += "\t\t*{dim} not detected on {num} cycles.\n".format(dim=current_name,
                                                                              num=int(p - tp))
            if fp != 0:
                messages += "\t\t*{dim} falsely detected on {num} cycles.\n".format(dim=current_name,
                                                                              num=int(fp))

            tp_total += tp
            fp_total += fp
            fn_total += fn
            tn_total += tn

        measures = []

        if (tp_total + fp_total) != 0:
            precision = tp_total / (tp_total + fp_total)
            measures.append(precision)

        if (tp_total + fn_total) != 0:
            recall = tp_total / (tp_total + fn_total)
            measures.append(recall)

        if (tn_total + fp_total) != 0:
            specificity = tn_total / (tn_total + fp_total)
            measures.append(specificity)

        messages += "\t\t{0:.2f}/{1:.2f} points\n".format(min(measures) * self.points,
                                                                            self.points)

        return min(measures), messages


class TestCollection(object):

    """A collection of test cases."""

    def __init__(self, tests, test_files=[], student_files=[], solution_files=[]):
        """
        Initialize the collection.

        :param tests: a list of tests to include
        :param test_files: the test files to use for all tests in the
                           collection, if provided
        :param student_files: the student files to use for all tests in
                              the collection, if provided
        """
        self.tests = tests
        for test in tests:
            test.test_files += test_files
            test.student_files += student_files
            test.solution_files += solution_files

    def run_all(self):
        """
        Run all test cases in the collection.

        :param files_directory: where to find test files
        :param assignment_directory: where to find student files
        :param grader_messages: the grader messages to use
        :returns: a tuple (percentage, messages)
        """
        results = []
        for test in self.tests:
            result = test.run()
            if result['status'] == 'Compilation Failed':
                del result['description']
                return [result]
            results.append(result)

        return results

def runProcess(arglist, timeout=8):
    p = Popen(arglist, stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = timeout)
    except TimeoutExpired:
        return {
          'returncode': -1,
          'stdout': '',
          'stderr': '',
          'timed_out': True
        }

    out = str(out)[2:-1].replace('\\n', '\n')
    error = str(error)[2:-1].replace('\\n', '\n')

    return {
      'returncode': p.returncode,
      'stdout': out,
      'stderr': error,
      'timed_out': False
    }
