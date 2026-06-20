from clang.cindex import CursorKind, TranslationUnit
from re import search
import re

def has_loops_or_conditionals(submissionFile):
    if re.search(r'for\s*\(', submissionFile):
        return False, ("Loops are not allowed")
    if re.search(r'while\s*\(', submissionFile):
        return False, ("Loops are not allowed")
    if re.search(r'if\s*\(', submissionFile):
        return False, ("Conditionals are not allowed")
    if re.search(r'switch\s*\(', submissionFile):
        return False, ("Conditionals are not allowed")

    return True, ("Good to Go")


def securityCheck(submissionFile, questionFile):
    questiontu, questioncontent = getTranslationUnitFromFileName(questionFile)
    submissiontu, submissioncontent = getTranslationUnitFromFileName(submissionFile)

    # No externs allowed
    newSubmissionContent = []
    for l in submissioncontent:
        if l == '':
            None
        elif "extern" in l:  # overkill: student defined variable cannot have name extern or contain extern.
            return False, (l + " not allowed for security.\n")
        else:
            newSubmissionContent.append(l)

    # getting headers from question file
    allowedHeaders =  []
    for l in questioncontent:
        if search(r'# *include', l):
            allowedHeaders.append(l.strip())

    for l in submissioncontent:
        if search(r'# *include', l):
            if l.strip() not in allowedHeaders:
                return False, ("Changes to headers not allowed\n")

    return True, ""

def getFunctionInfo(questionFile):
    tu, content = getTranslationUnitFromFileName(questionFile)
    func = findFunction(tu)
    name = func.spelling
    returnType = func.result_type.spelling
    argumentList = getArguments(func, content)
    header = getFunctionHeader(func, content)
    includes = []
    for l in content:
        if search(r'# *include', l):
            line = l.strip()
            if 'stdio.h' not in line:
                includes.append(line)

    return name, returnType, argumentList, header, includes

def getTranslationUnitFromFileName(filename):
    lines = readFile(filename)
    mergedLines = listToString(lines)
    tu = TranslationUnit.from_source(filename, unsaved_files=[(filename,mergedLines)])
    return tu, mergedLines.split('\n')

def readFile(fileName):
    file = open(fileName, 'r')
    lines = file.readlines()
    file.close()
    for i in range(len(lines)):
        lines[i] = lines[i].rstrip()
    return lines

def listToString(listOfStrings):
    combinedString = ''
    for line in listOfStrings:
        combinedString = combinedString + line + '\n'
    return combinedString

def findFunction(tu): # returns first defined function
    for child in tu.cursor.get_children():
        if child.kind == CursorKind.FUNCTION_DECL and child.is_definition() == True:
            return child

def getArguments(funcCursor, content):
    args = []
    for arg in funcCursor.get_arguments():
        argument = {}
        argument['name'] = arg.spelling
        argument['type'] = getTextFromNode(arg, content)[:-len(argument['name'])]
        args.append(argument)
    return args

def getFunctionHeader(funcCursor, content):
    for c in funcCursor.get_children():
        if c.kind == CursorKind.COMPOUND_STMT:
            body = c
            break;
    return getTextFromLocationRange(funcCursor.extent.start, body.extent.start, content) + ';'

def getTextFromNode(cursor, content):
    start = cursor.extent.start
    end = cursor.extent.end

    return getTextFromLocationRange(start, end, content)

def getTextFromLocationRange(start, end, content):
    if (start.line == end.line):
        return content[start.line - 1][start.column - 1:end.column -1]
    else:
        text = ""
        for i in range(start.line - 1, end.line):
            if i == start.line - 1:
                text = text + content[i][start.column-1:] + '\n'
            elif i == end.line - 1:
                text = text + content[i][:end.column]
            else:
                text = text + content[i] + '\n'

    return text
