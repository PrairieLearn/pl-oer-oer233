#!/bin/bash

##### SETUP #####
echo "Setting up..."

JOB_DIR='/grade'
STUDENT_DIR="$JOB_DIR/student"
SERVER_FILES_COURSE_DIR="$JOB_DIR/serverFilesCourse/sp26spimbot_autograder"
TEST_DIR="$JOB_DIR/tests"

# Student files, test files, and serverFilesCourse files will be merged into this directory
AG_DIR="$JOB_DIR/run"
# Results should end up in this directory
RESULTS_DIR="$JOB_DIR/results"

mkdir "$AG_DIR"
mkdir "$RESULTS_DIR"

# Copy the entire tests directory
cp -av $TEST_DIR $AG_DIR
# Copy the student's code
cp -rv $STUDENT_DIR/. $AG_DIR

# Copy the grader script and support files into the run directory
cp -v "$SERVER_FILES_COURSE_DIR/grader.py" $AG_DIR
cp -v "$SERVER_FILES_COURSE_DIR/QtSpimbot" $AG_DIR
cp -v "$SERVER_FILES_COURSE_DIR/interrupt_handler_user_segment.s" $AG_DIR

# give the ag user ownership of the run folder
chown -R ag $AG_DIR
chmod -R +rw $AG_DIR

# Create tmp directory for Qt runtime and fontconfig cache
# 700 required by QStandardPaths
mkdir -p "$AG_DIR/tmp"
chmod 700 "$AG_DIR/tmp"
chown -R ag "$AG_DIR/tmp"

# pulling the latest spimbot binary from release repo
git clone https://github.com/cs233/spimbot-binaries $AG_DIR/spimbot-binaries
if [ -e "$AG_DIR/spimbot-binaries/linux_x86_64/QtSpimbot" ]; then
    cp $AG_DIR/spimbot-binaries/linux_x86_64/QtSpimbot $AG_DIR
else
    echo "failed to clone the spimbot-binaries repo, defaulting to pre-uploaded version"
fi;

# make sure spim binary is executable
chmod +x "$AG_DIR/QtSpimbot"

# print the current spimbot version
echo "$($AG_DIR/QtSpimbot -v)"

##### EXECUTION #####
echo "Starting grading..."

cd $AG_DIR

# run the autograder as non-root
# THIS IS IMPORTANT
# we do the capturing ourselves, so that only the stdout of the autograder is used and that we aren't relying on any files that the student code could easily create
# we are also running the autograder as a limited user called ag
/usr/bin/sudo -H -u ag python3 grader.py > results.json

# get the results from the file
cp "$AG_DIR/results.json" "$RESULTS_DIR/results.json"

echo "Grading complete!"
