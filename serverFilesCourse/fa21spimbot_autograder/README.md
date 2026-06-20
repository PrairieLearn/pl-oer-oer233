# spimbot autograder

An autograder for Fall 2021 Lab 9. This only covers setting up the grader and
preparing the files. Most of the heavy-lifting is done by the `QtSpimbot`
binary itself. This means the test cases are embedded in the `QtSpimbot` binary
and any changes to the tests need to be made elsewhere and the binary
re-compiled.

## Using This Autograder

To use this autograder with a question (for lab 9), we'll need the following
snippet of configuration in question's `info.json`:

```
{
  ...
  "gradingMethod": "External",
  "externalGradingOptions": {
    "enabled": true,
    "image": "cs233illinois/grader-qtspimbot",
    "serverFilesCourse": ["fa21spimbot_autograder/"],
    "entrypoint": "/grade/serverFilesCourse/fa21spimbot_autograder/run.sh",
    "timeout": 30
  }
}
```

## Docker Image

The autograder needs to be run within a docker image that contains Python3 and
Qt5, with a few special settings. Using the docker image as mentioned in the
example above should work.

## Timeout

The actual execution of tests (using `QtSpimbot`) might take a while, so the
grader restricts it to about 25 seconds. So to be safe, the question should
allow about 30 seconds for the entire autograder timeout in `info.json`, which
according to the [docs][pl-docs] is the default for external graders.

[pl-docs]: https://prairielearn.readthedocs.io/en/latest/externalGrading/

## `tests` directory

The lab question should have this file hierarchy:

```
your_lab_question
├── info.json
├── question.html
├── server.py
├── ...
└── tests
    ├── details.json
    └── ...
```

## `details.json`

This json file is how we specify parameters to the grader. Supported parameters
are below:

| Parameter | Type | Description |
|-----------|------|-------------|
| `problem` | str (required) | The name of the student assembly file. |
| `part` | str (required) | Is it `part1` or `part2`? |
