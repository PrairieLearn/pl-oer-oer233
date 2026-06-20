import random
import os

OPTIONS = ["q01", "q02", "q03", "q04", "q05", "q06", "q07", "q08"]

def read_question(data, option):
    with open(f'specs/{option}.txt', 'r') as file:
        data["params"]["code"] = file.read()

def generate(data):

    idx = random.randint(0, len(OPTIONS)-1) # pick a random question from OPTIONS
    read_question(data, OPTIONS[idx])

    if OPTIONS[idx] == "q01":
        data["params"]["a"] = 'correct="false"'
        data["params"]["b"] = 'correct="true"'
        data["params"]["c"] = 'correct="false"'
        data["params"]["d"] = 'correct="false"'
        data["params"]["action"] = 'always go north'

    elif OPTIONS[idx] == "q02":
        data["params"]["a"] = 'correct="true"'
        data["params"]["b"] = 'correct="false"'
        data["params"]["c"] = 'correct="false"'
        data["params"]["d"] = 'correct="false"'
        data["params"]["action"] = 'turn 90 degrees to the left'

    elif OPTIONS[idx] == "q03":
        data["params"]["a"] = 'correct="false"'
        data["params"]["b"] = 'correct="false"'
        data["params"]["c"] = 'correct="true"'
        data["params"]["d"] = 'correct="false"'
        data["params"]["action"] = 'turn 90 degrees to the right'

    elif OPTIONS[idx] == "q04":
        data["params"]["a"] = 'correct="false"'
        data["params"]["b"] = 'correct="false"'
        data["params"]["c"] = 'correct="false"'
        data["params"]["d"] = 'correct="true"'
        data["params"]["action"] = 'always go south'

    elif OPTIONS[idx] == "q05":
        data["params"]["a"] = 'correct="true"'
        data["params"]["b"] = 'correct="false"'
        data["params"]["c"] = 'correct="false"'
        data["params"]["d"] = 'correct="false"'
        data["params"]["action"] = 'keep going in the same direction'

    elif OPTIONS[idx] == "q06":
        data["params"]["a"] = 'correct="false"'
        data["params"]["b"] = 'correct="true"'
        data["params"]["c"] = 'correct="false"'
        data["params"]["d"] = 'correct="false"'
        data["params"]["action"] = 'always go east'

    elif OPTIONS[idx] == "q07":
        data["params"]["a"] = 'correct="false"'
        data["params"]["b"] = 'correct="false"'
        data["params"]["c"] = 'correct="true"'
        data["params"]["d"] = 'correct="false"'
        data["params"]["action"] = 'turn around'

    elif OPTIONS[idx] == "q08":
        data["params"]["a"] = 'correct="false"'
        data["params"]["b"] = 'correct="false"'
        data["params"]["c"] = 'correct="false"'
        data["params"]["d"] = 'correct="true"'
        data["params"]["action"] = 'always go west'
    # correct is a list of test cases for the autograder, one test case per row
#    data['params']['solution'] = solution

    return data