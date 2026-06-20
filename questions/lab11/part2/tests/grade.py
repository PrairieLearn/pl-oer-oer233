def grade_unit_tests(recorded_stdout):
    lines = [each.strip() for each in recorded_stdout.split('\n') if each.strip() != '']
    unit_tests_results = lines[-1]

    failed_cases = []
    failed_cases_dict = {'Extract': 'extract', 'Address': 'get address', 'NumBits': 'num bits'}
    for l in lines:
        line = l.strip()
        if 'FAILED' not in line or 'listed below' in line: continue
        case = line.split()[-3]
        if '.' not in case: continue
        case = case.split('.')[1]
        if case not in failed_cases:
            failed_cases.append(case)

    tests = []
    i = 1
    for key in failed_cases_dict:
        t = {}
        t['name'] = "Unit Test " + str(i)
        t['max_points'] = 16 / 3
        if key in failed_cases:
            t['points'] = 0
        else:
            t['points'] = t['max_points']
        tests.append(t)
        i += 1

    return tests

def grade_trace_test(recorded_stdout, correct_output):
    if recorded_stdout == "":
        return 0
        
    lines = [each.strip() for each in recorded_stdout.split('\n') if each.strip() != '']

    with open(correct_output, 'r') as f:
        correctlines = [each.strip() for each in f.readlines() if each.strip() != '']

    # test_name = ' '.join([write_back[wr_back], ',', write_allocate[wr_alloc], 'for config', str(offset)])
    # test_name = ''.join(['{:>8}'.format(c) for c in conf]) + '\t({}, {})'.format(write_back[wr_back], write_allocate[wr_alloc])
    if (correctlines == lines):
        score = 1
        # score += 0.0625
        # track_points[(wr_back, wr_alloc)][0] += 4
        # track_points[(wr_back, wr_alloc)][1] += grader_messages['passed_test'].format(test_name=test_name)
    elif (correctlines[-2:] == lines[-2:]):
        score = 0.5
        # score += 0.03125
        # track_points[(wr_back, wr_alloc)][0] += 2
        # track_points[(wr_back, wr_alloc)][1] += grader_messages['partial_passed_test'].format(test_name=test_name, message='Incorrect values in cache but reads, writes, accesses, hits correct')
    elif (correctlines[-1:] == lines[-1:]):
        score = 0.25
        # score += 0.015625
        # track_points[(wr_back, wr_alloc)][0] += 1
        # track_points[(wr_back, wr_alloc)][1] += grader_messages['partial_passed_test'].format(test_name=test_name, message='Incorrect values in cache, reads incorrect, writes incorrect, but accesses, hits correct')
    else:
        score = 0
        # track_points[(wr_back, wr_alloc)][1] += grader_messages['failed_test'].format(test_name=test_name)

    # for tup in track_points:
    # results += str(track_points[tup][1])
    #
    # os.remove(tester_path)
    # remove_object_files(theirs)

    return score
