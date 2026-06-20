#!/bin/bash

# Move the files from the testing app from the /grade folder created during the
# container launch to the copied-over app folder created at container build.
# This alleviates the time required to copy all the node modules and the large
# chromium binary because we've already done that when building the container.
mv /grade/serverFilesCourse/datapath_simulator_autograder/test_system/* /bundle_app/

# Start the PHP dev server so we can server svgs to chrome :(
php -S 0.0.0.0:8080&

# Make the dir that will hold the output from the grader
mkdir -p /grade/results/

# Debug listings for the prarielearn panel
# cat /grade/tests/testCases.json

# Make results file
touch /grade/results/results.json
# echo "{\"score\":1.0}" > /grade/results/results.json

# Test node
# node /grade/serverFilesCourse/datapath_simulator_autograder/test_system/index.js

node /bundle_app/index.js