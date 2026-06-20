#!/usr/bin/env python3
from __future__ import print_function
import os
import argparse
import proxy

def main():
    args = setup_args()
    paths = report_paths(args.checkout_directory)
    for path in paths:
        if not args.commit_only:
            if add_files(path, args.lab_number, args.filename) == 0:
                if not args.add_only:
                    commit_files(path, args.lab_number)
            else:
                print("add failed for " + path)
        else:
            commit_files(path, args.lab_number)

def setup_args():
    parser = argparse.ArgumentParser(description="Provide a shell independent way to svn add and commit grades")
    parser.add_argument("checkout_directory",
                        help="path to cs233 checkout directory")
    parser.add_argument("lab_number", help="the number of the graded lab")
    parser.add_argument("filename", help="the name of the grade report file")
    parser.add_argument("--add_only", "-a", action="store_true", help="svn add only")
    parser.add_argument("--commit_only", "-c", action="store_true", help="svn commit only")

    return parser.parse_args()

def add_files(path, lab_number, filename):
    grades = os.path.join(path, "_grades")
    if not os.path.isdir(grades)
        os.mkdir(grades)
    mov = ["mov",
           os.path.join(path, "Lab{}".format(lab_number), filename),
           os.path.join(grades, filename)]
    result = proxy.execute(mov, stdout=proxy.PIPE, stderr=proxy.PIPE)
    print(result["stdout"])
    print(result["stderr"])
    # -C tells git to run the command inside the student's directory
    # Necessary to use the correct git repo
    add = ["git", "-C", path, "add", os.path.join("_grades", filename)]
    result = proxy.execute(add, stdout=proxy.PIPE, stderr=proxy.PIPE)
    print(result["stdout"])
    print(result["stderr"])
    return result["returncode"]

def commit_files(path, lab_number):
    commit = (["git", "-C", path, "commit", "-m", "Add lab {} grade reports".format(lab_number)])
    result = proxy.execute(commit, stdout=proxy.PIPE, stderr=proxy.PIPE)
    print(result["stdout"])
    print(result["stderr"])
    push = ["git", "-C", path, "push", "origin", "Lab1-1_Grades"]
    result = proxy.execute(push, stdout=proxy.PIPE, stderr=proxy.PIPE)
    print(result["stdout"])
    print(result["stderr"])
    return result["returncode"]


def report_paths(checkout_directory):
    netids = os.listdir(checkout_directory)
    return [os.path.join(checkout_directory,
                         netid) for netid in netids]

if __name__ == "__main__":
    main()
