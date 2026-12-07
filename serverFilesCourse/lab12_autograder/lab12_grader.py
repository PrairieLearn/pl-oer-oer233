from json import dumps, loads, load
from subprocess import Popen, PIPE, TimeoutExpired
from re import search, finditer, DOTALL

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"
TIMEOUT = 25

IMAGE_NAMES = {'image1', 'image2'}
ASSIGNMENT_OPERATORS = {
    '=', '+=', '-=', '*=', '/=', '%=', '<<=', '>>=', '&=', '|=', '^='
}
TOKEN_PATTERN = r'[A-Za-z_]\w*|<<=|>>=|\+\+|--|->|\+=|-=|\*=|/=|%=|&=|\|=|\^=|==|!=|<=|>=|&&|\|\||::|[^\s]'


def validation_error(message):
    return {
        "gradable": False,
        "message": message,
        "score": 0
    }


def strip_comments_and_literals(source):
    """Blank comments and literal contents while preserving newlines."""
    pattern = r'//[^\n]*|/\*.*?\*/|R"([^ ()\\\t\r\n]{0,16})\(.*?\)\1"|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''

    def blank(match):
        return ''.join('\n' if c == '\n' else ' ' for c in match.group(0))

    return __import__('re').sub(pattern, blank, source, flags=DOTALL)


def tokenize(source):
    return [match.group(0) for match in finditer(TOKEN_PATTERN, source)]


def matching_left(tokens, right, opening, closing):
    depth = 1
    for i in range(right - 1, -1, -1):
        if tokens[i] == closing:
            depth += 1
        elif tokens[i] == opening:
            depth -= 1
            if depth == 0:
                return i
    return None


def expression_start(tokens, position):
    """Find a conservative left boundary for an assignment target."""
    parens = brackets = 0
    for i in range(position - 1, -1, -1):
        token = tokens[i]
        if token == ')':
            parens += 1
        elif token == '(':
            if parens:
                parens -= 1
            else:
                return i + 1
        elif token == ']':
            brackets += 1
        elif token == '[':
            if brackets:
                brackets -= 1
            else:
                return i + 1
        elif parens == 0 and brackets == 0 and token in {';', '{', '}', ',', '?', ':'}:
            return i + 1
    return 0


def expression_end(tokens, position):
    parens = brackets = 0
    for i in range(position + 1, len(tokens)):
        token = tokens[i]
        if token == '(':
            parens += 1
        elif token == ')':
            if parens:
                parens -= 1
            else:
                return i
        elif token == '[':
            brackets += 1
        elif token == ']':
            if brackets:
                brackets -= 1
            else:
                return i
        elif parens == 0 and brackets == 0 and token in {';', '{', '}', ','}:
            return i
    return len(tokens)


def validate_submission_source(source):
    clean = strip_comments_and_literals(source)
    tokens = tokenize(clean)

    # A lambda is an additional callable body even though it is not a FunctionDecl.
    if search(r'\[[^\]]*\]\s*(?:\([^{};]*\))?\s*(?:mutable\s*)?(?:noexcept\s*)?(?:->[^{;]+)?\{', clean):
        return validation_error(
            "Defining additional functions or lambdas is not allowed.\n"
            "All transformations must be implemented inside filter().\n")

    # At file scope, a ')' immediately preceding a body identifies a function
    # definition. The only permitted definition is the required filter function.
    brace_depth = 0
    definitions = []
    for i, token in enumerate(tokens):
        if token == '{':
            if brace_depth == 0 and i > 0 and tokens[i - 1] == ')':
                left_paren = matching_left(tokens, i - 1, '(', ')')
                if left_paren is not None and left_paren > 0:
                    definitions.append(tokens[left_paren - 1])
            brace_depth += 1
        elif token == '}':
            brace_depth = max(0, brace_depth - 1)

    if definitions != ['filter']:
        return validation_error(
            "Defining additional functions or lambdas is not allowed.\n"
            "The submission must define exactly one function named filter().\n")

    cast_names = {'reinterpret_cast', 'static_cast', 'const_cast', 'dynamic_cast'}
    for i, token in enumerate(tokens):
        if token not in cast_names:
            continue
        try:
            argument_start = tokens.index('(', i + 1)
        except ValueError:
            continue
        end = expression_end(tokens, argument_start)
        if IMAGE_NAMES.intersection(tokens[argument_start + 1:end]):
            return validation_error(
                "Casting image1 or image2, or a value taken directly from them, is not allowed.\n")

    # Catch common C-style casts applied directly to an image expression. This is
    # deliberately narrow so ordinary parenthesized expressions remain legal.
    if search(r'\([^()]*\*[^()]*\)\s*(?:\(*\s*)?(?:image1|image2)\b', clean):
        return validation_error(
            "Casting image1 or image2, or a value taken directly from them, is not allowed.\n")

    for i, token in enumerate(tokens):
        if token in ASSIGNMENT_OPERATORS:
            start = expression_start(tokens, i)
            target = tokens[start:i]
            end = expression_end(tokens, i)
            value = tokens[i + 1:end]

            if IMAGE_NAMES.intersection(target):
                return validation_error(
                    "Direct modification of image1 or image2 is not allowed.\n"
                    "Image data may only be modified by the provided filter functions.\n")

            # Reject simple aliases such as `auto p = image2[i]` and
            # `pixel_t **p = image1`. Assignments to scalar expressions that read
            # image data are rejected too, since they bypass cache instrumentation.
            if token == '=' and IMAGE_NAMES.intersection(value):
                return validation_error(
                    "Creating an alias of image1 or image2 is not allowed.\n"
                    "Use image pointers only in calls to the provided filter and prefetch functions.\n")

        elif token in {'++', '--'}:
            start = expression_start(tokens, i)
            end = expression_end(tokens, i)
            if IMAGE_NAMES.intersection(tokens[start:end]):
                return validation_error(
                    "Direct modification of image1 or image2 is not allowed.\n"
                    "Image data may only be modified by the provided filter functions.\n")

    return None

def check(submission):
    # very basic checks
    f = open(submission, 'r');
    lines = f.readlines()
    f.close()

    error = validate_submission_source(''.join(lines))
    if error is not None:
        print(dumps(error))
        exit()

    lines = map(lambda l: l.replace('__builtin_prefetch', 'builtin_prefetch'), lines)
    lines = ['void builtin_prefetch(const void *addr, ...);\n'] + list(lines)

    for l in lines:
        if search(r'# *include', l):
            if "filter.h" not in l:
                out = {
                    "gradable": False,
                    "message": l + '\nIncluding any additional files is not allowed.\n',
                    "score": 0
                }
                print(dumps(out))
                exit()
        elif "extern" in l:
            out = {
                "gradable": False,
                "message": l + '\nAccessing extern variables is not allowed.\n',
                "score": 0
            }
            print(dumps(out))
            exit()

        elif "__builtin_prefetch" in l:
            out = {
                "gradable": False,
                "message": '\nReplace __builtin_prefetch with PL specific function builtin_prefetch.\n',
                "score": 0
            }
            print(dumps(out))
            exit()

    # dumping file with changes
    f = open(submission, 'w')
    for l in lines:
        f.write(l)
    f.close()

    # compilation check
    p = Popen(["clang++", "--std=c++17", "-c", submission, "-o", "compilation_check.o"], stdout=PIPE, stderr=PIPE)
    retCode = p.wait()
    if retCode != 0:
        out = {
            "gradable": False,
            "message": str(p.communicate()[1])[2:-1].replace('\\n', '\n'),
            "score": 0
        }
        print(dumps(out))
        exit()

def compile_and_run(init, question, submission, cache):
    f = open(submission);
    lines = f.readlines()
    f.close()

    for i in range(len(lines)):
        if search(r'# *include', lines[i]):
            if "filter.h" in lines[i]:
                lines[i] = lines[i].replace("filter.h", 'filter_definitions.h')
                break

    submission = 'm_' + submission
    f = open(submission, 'w')
    for l in lines:
        f.write(l)
    f.close()

    files = [init, question, submission, 'main.cpp', 'cachesim.cpp', 'instrumented_filter.cpp', 'access.cpp']
    argsForPopen = ["clang++", "--std=c++17", "-o", "test"] + files
    p = Popen(argsForPopen, stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = TIMEOUT)
    except TimeoutExpired:
        out = {
            "gradable": False,
            "message": "Compilation failed with 25s timeout. Report error if you see this.",
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    retCode = p.returncode
    if retCode != 0:
        out = {
            "gradable": False,
            "message": "Compilation failed. Report error if error is not in submission.cpp:\n" + str(error)[2:-1].replace('\\n', '\n'),
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    p = Popen(["./test", str(cache['size']), str(cache['bsize']),
                         str(cache['asso']), str(cache['prefetch_delay'])], stdout=PIPE, stderr=PIPE)

    try:
        out, error = p.communicate(timeout = TIMEOUT)
    except TimeoutExpired:
        out = {
            "gradable": False,
            "message": "Submission timed out: Check for long running / infinite loops.",
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    retCode = p.returncode
    if retCode != 0:
        error = ''
        if retCode == -11:
            error = "Segmentation Fault"

        out = {
            "gradable": False,
            "message": "Runtime Error. Error code is: " + str(retCode) + ". Error message is: \n\n" + error,
            "succeeded": False,
            "score": 0
        }
        print(dumps(out))
        exit()

    result = str(out)[2:-1].replace('\\n', '\n')
    f = open("rawTestResults.json", 'w')
    f.write(result)
    f.close()
    return loads(result)

def grade(data, result):
    tests = []
    score = 0

    out = {}
    out['name'] = 'Performance'
    out['max_points'] = 1
    if result['match'] == True:
        questionMisses = result['Question']['Accesses'] - result['Question']['Hits']
        submissionMisses = result['Submission']['Accesses'] - result['Submission']['Hits']

        scoring = [     { "threshold": 270000, "score" : 1},
                        { "threshold": 300000, "score" : 0.9},
                        { "threshold": 350000, "score" : 0.8},
                        { "threshold": 430000, "score" : 0.7},
                        { "threshold": 1300000, "score" : 0.6},
                        { "threshold": 1800000, "score" : 0.5},
                        { "threshold": 2400000, "score" : 0.4},
                        { "threshold": 2800000, "score" : 0.25} ]

        for threshold in scoring:
            limit = threshold['threshold']
            credit = threshold['score']

            if submissionMisses <= limit:
                score = credit
                break

        out['points'] = score
        out['message'] = ("Original Misses     : " + str(questionMisses) + '\n'
                        + "Submission Misses   : " + str(submissionMisses) + '\n'
                        + "\nNote: The miss count does not include prefetch accesses.\n"
              )
    else:
        out['message'] = "Results of submission code do not match the result of question code."
        out['points'] = 0

    tests.append(out)

    output = {}
    output["tests"] = tests
    output["succeeded"] = True
    output["score"] = score
    return output

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    submission = 'filter_submission.cpp'
    check(submission)
    question = "filter.cpp"
    init = 'init_filter.cpp'
    result = compile_and_run(init, question, submission, data['params']['cache'])
    out = grade(data, result)

    print(dumps(out))
    return

if __name__ == "__main__":
    main()
