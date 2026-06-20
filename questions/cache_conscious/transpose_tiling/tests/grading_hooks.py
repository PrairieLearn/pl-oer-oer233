def gradeCheckbox(config, data, submitted, checkbox_grade):
    #    Return a value between 0 and 1 to replace grade for checkbox.
    #    Return None not to override anything
    return None

def gradeCase(config, data, case):
    #    Return a value between 0 and 1 to replace grade for a case.
    #    Return None not to override anything
    return None

def overrideGrading(config, data, results, currentGrading):
    tests = []
    final_score = 0
    grading = {}

    numCases = results['cases']
    score = 0
    for i in range(numCases):
        out = {}
        out['name'] = 'Performance Case'
        out['max_points'] = 1
        case = results['case' + str(i)]
        if case['match'] == True:
            questionMisses = case['Question']['Accesses'] - case['Question']['Hits']
            submissionMisses = case['Submission']['Accesses'] - case['Submission']['Hits']

            scoring = config['scoring']['limits']

            for threshold in scoring:
                limit = threshold['threshold']
                credit = threshold['score']

                if submissionMisses <= limit:
                    score = credit
                    break

            out['points'] = score
            out['message'] = ("Original Misses     : " + str(questionMisses) + '\n'
                            + "Submission Misses   : " + str(submissionMisses) + '\n'
                            + "\nNote: The miss count does not include prefetch accesses.\n"
                  )
        else:
            out['message'] = "Results of submission code do not match the result of question code."
            out['points'] = 0

        tests.append(out)

    grading['final_score'] = score
    grading['tests'] = tests
    return grading
