def grade(data):

    feedback = ''
    score = 1
    for ii in range(8):
        submittedR = data["submitted_answers"]["R"+str(ii)+"_final"]
        submittedR = submittedR.replace(" ", "")
        submittedR = submittedR.lower()
        if data["correct_answers"]["R"+str(ii)+"_final"] != submittedR:
            score = 0
            data["partial_scores"]["R"+str(ii)+"_final"] = {'score': 0}
        else:
            data["partial_scores"]["R"+str(ii)+"_final"] = {'score': 1}

        submittedM = data["submitted_answers"]["M"+str(ii)+"_final"]
        submittedM = submittedM.replace(" ", "")
        submittedM = submittedM.lower()
        if data["correct_answers"]["M"+str(ii)+"_final"] != submittedM:
            score = 0
            data["partial_scores"]["M"+str(ii)+"_final"] = {'score': 0}
        else:
            data["partial_scores"]["M"+str(ii)+"_final"] = {'score': 1}

    data["score"] = score

    return data

