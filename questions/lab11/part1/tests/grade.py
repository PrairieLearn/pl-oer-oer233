def test_exact_match(stdout, correct_answers):
    score = 1
    for index, line in enumerate(stdout.split('\n')):
        line = line.strip()

        if index >= len(correct_answers):
            break

        student_output = line.strip()
        correct_output = correct_answers[index]
        if correct_output != student_output:
            score = 0

    return score
