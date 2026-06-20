# spimbot autograder

An autograder for Spimbot. The scripts included here sets up the grader and prepares all the files, and autograder needs to run within the `grader-qtspimbot` docker image. The configuration file for the docker container can be found in the [webtop spimbot](https://github.com/cs233/webtop-spimbot) repo

Most of the heavy-lifting is done by the `QtSpimbot` binary itself. The `run.sh` will attempt to auto-update the binary with the latest release from [spimbot-binaries](https://github.com/cs233/spimbot-binaries).  

List of files in this directory:

- `run.sh`: this is the entry point for PL to setup the autogradring environment;
- `grader.py`: this scripts handles the grading logic (for example run spimbot for three times with different seeds and take the highest out of it);
- `QtSpimbot`: this file is kept here incase `git clone` fails, you should use the `linux_x86_64` version.

Testing the grading script locally:

- create the necessary directories: `tmp`, and `tests` with `details.json` in it, for example:
    ```json 
    {
        "problem": "onboarding",
        "part": "onboarding"
    }
    ```
- put the test assembly files in the root directory (autograder), the filename should match the problem field of the json file mentioned above.
- run `python grader.py`
