# Spimbot Autograder

An autograder for Fall 2022 Lab 9. This only covers setting up the grader and preparing the files. Most of the heavy-lifting is done by the `QtSpimbot` binary itself, and autograder needs to run within the `grader-qtspimbot` docker image. 

Changes from SP22:
* Updated binary to powerwashing game
* Removed implicit timeout (timeout should be set only by a question's `info.json`)

For further details, see `sp22spimbot_autograder`and `fa21spimbot_autograder`.
