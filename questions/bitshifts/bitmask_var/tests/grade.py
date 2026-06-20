def grade(recorded_stdout, x):
    if recorded_stdout.strip() == str(x):
        return 1
    else:
        return 0
