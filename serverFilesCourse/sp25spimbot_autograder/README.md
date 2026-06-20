# spimbot autograder

An autograder for Spring 2025 Lab 10. This only covers setting up the grader and
preparing the files. Most of the heavy-lifting is done by the `QtSpimbot`
binary itself, and autograder needs to run within the `grader-qtspimbot` docker
image. Since there's some changes to the binary, we create new autograder to
handle calling the binary, otherwise this is mostly the same as FA21. For
further details, see `fa21spimbot_autograder`.
