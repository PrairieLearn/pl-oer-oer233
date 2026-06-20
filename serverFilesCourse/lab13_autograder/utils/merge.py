#!/usr/bin/python

import argparse
import csv
import collections
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", nargs="+", help="input csv files")
    parser.add_argument("-o", "--out", nargs="?", type=argparse.FileType("w"),
                        default=sys.stdout, help="output csv file")
    args = parser.parse_args()

    scores = collections.defaultdict(float)
    for filename in args.filename:
        with open(filename) as f:
            reader = csv.reader(f)
            for netid, score in reader:
                scores[netid] += float(score)

    for netid, score in sorted(scores.items()):
        print("{},{}".format(netid, score), file=args.out)


if __name__ == "__main__":
    main()
