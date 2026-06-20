#! /usr/bin/python3
import sys, math, sympy, random
import cgrader
from re import search
import re

def std_lib_check(submissionFile):
    if re.search(r'bitset', submissionFile) or re.search(r'tostring', submissionFile) or re.search(r'stoi', submissionFile):
        return False, ("Use of std namespace beyond what was provided is not allowed")

    return True, ""


def securityCheck(submissionFile, questionFile):
    # getting headers from question file
    allowedHeaders =  []
    for l in questionFile:
        if search(r'# *include', l):
            allowedHeaders.append(l.strip())

    for l in submissionFile:
        if search(r'# *include', l):
            if l.strip() not in allowedHeaders:
                return False, ("Changes to headers are not allowed\n")

    return True, ""


class TestGrader(cgrader.CPPGrader):

    def tests(self):
        questionFile = '/grade/tests/question.cpp'
        submissionFile = 'extractMessage.cpp'
        header = '/grade/tests/extractMessage.h'

        questionLines = open(questionFile).readlines()
        submissionLines = open(submissionFile).readlines()

        isSecure, secureWarnings = securityCheck(submissionLines, questionLines)

        # Check for illegal function calls

        submissionFile = open(submissionFile).read()
        isValid, libWarnings = std_lib_check(submissionFile)

        if not isSecure:
            self.result['message'] = secureWarnings
            raise cgrader.UngradableException()
        if not isValid:
            self.result['message'] = libWarnings
            raise cgrader.UngradableException()

        self.test_compile_file('extractMessage.cpp', 'main', main_file='/grade/tests/main.cpp',
                       flags=['-I/grade/tests'], points = 0, add_warning_result_msg=False)

        test0 = self.data['params']['test0']
        out0 = ', '.join(map(str, self.data['params']['out0']))
        in0 = self.data['params']['in0']
        length0 = self.data['params']['length0']

        self.test_run('./main',
                      f'{length0}\n' + '\n'.join(map(str, in0)),
                      f'[{out0}]', name=f'1 word: {test0}')

        test1 = self.data['params']['test1']
        out1 = ', '.join(map(str, self.data['params']['out1']))
        in1 = self.data['params']['in1']
        length1 = self.data['params']['length1']

        self.test_run('./main',
                      f'{length1}\n' + '\n'.join(map(str, in1)),
                      f'[{out1}]', name=f'3 words: {test1}')

        test2 = self.data['params']['test2']
        out2 = ', '.join(map(str, self.data['params']['out2']))
        in2 = self.data['params']['in2']
        length2 = self.data['params']['length2']

        self.test_run('./main',
                      f'{length2}\n' + '\n'.join(map(str, in2)),
                      f'[{out2}]', name=f'5 words: {test2}')


        test3 = self.data['params']['test3']
        out3 = ', '.join(map(str, self.data['params']['out3']))
        in3 = self.data['params']['in3']
        length3 = self.data['params']['length3']

        self.test_run('./main',
                      f'{length3}\n' + '\n'.join(map(str, in3)),
                      f'[{out3}]', name=f'100s of words: You do not want to know')


g = TestGrader()
g.start()


