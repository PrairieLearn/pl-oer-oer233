from json import dumps, loads, load
from subprocess import Popen, PIPE, TimeoutExpired
from grade import generate, grade

INFO_PATH = "./../data/data.json"
STUDENT_PATH = "./../student/"

def main():
    with open(INFO_PATH, encoding="utf-8") as fp:
        data = load(fp)

    generate(data)
    message = grade(data)
    out = {}
    out['score'] = data["score"]
    out['message'] = message

    # Fix for floating point additions resulting in > 1
    if out['score'] > 1:
        out['score'] = 1

    print(dumps(out))
    return

if __name__ == "__main__":
    main()
