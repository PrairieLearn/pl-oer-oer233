import random 

INGREDIENTS = [
    "Apples",
    "Bananas",
    "Chocolate",
    "Dairy"
]

# RULES
# 0 - AND
# 1 - OR
# 2 - NAND
# 3 - XOR
# 4 - NOR
# 5 - IF
# 6 - IFF

RULE_TEXT_PRE = [
    "A smoothie must have both ",
    "A smoothie must have at least one of ",
    "A smoothie cannot have both ",
    "A smoothie must have either ",
    "A smoothie must have neither ",
    "If a smoothie has ",
    "A smoothie may have "
]

RULE_TEXT_MID = [
    " and ",
    " and ",
    " and ",
    " or ",
    " nor ",
    " then it must also have ",
    " if and only if it also has "
]

RULE_TEXT_POST = [
    ".",
    ".",
    ".",
    " but not both.",
    ".",
    ".",
    "."
]

def generate(data):

    #pick N random rules, must all be different
    N = 2
    rules = "<ul>"
    old_rule = len(RULE_TEXT_PRE)
    rule_nums = random.sample(range(len(RULE_TEXT_PRE)), N)
    TABLE_OUT = ['1']*16

    # Generate rules and truth table outputs
    for x in range(N):
        #pick two ingredients for rule 0
        ing = random.sample(range(len(INGREDIENTS)), 2)

        rules = rules + "<li>" + RULE_TEXT_PRE[rule_nums[x]] + INGREDIENTS[ing[0]] + RULE_TEXT_MID[rule_nums[x]] + INGREDIENTS[ing[1]] + RULE_TEXT_POST[rule_nums[x]] + "</li>"

        for y in range(16):
            in_str = '{0:04b}'.format(y)

            if rule_nums[x] == 0: # 0 - AND
                if in_str[ing[0]] == '0' or in_str[ing[1]] == '0':
                    TABLE_OUT[y] = '0'
            elif rule_nums[x] == 1: # 1 - OR
                if in_str[ing[0]] == '0' and in_str[ing[1]] == '0':
                    TABLE_OUT[y] = '0'
            elif rule_nums[x] == 2: # 2 - NAND
                if in_str[ing[0]] == '1' and in_str[ing[1]] == '1':
                    TABLE_OUT[y] = '0'
            elif rule_nums[x] == 3: # 3 - XOR
                if (in_str[ing[0]] == '0' and in_str[ing[1]] == '0') or (in_str[ing[0]] == '1' and in_str[ing[1]] == '1'):
                    TABLE_OUT[y] = '0'
            elif rule_nums[x] == 4: # 4 - NOR
                if in_str[ing[0]] == '1' or in_str[ing[1]] == '1':
                    TABLE_OUT[y] = '0'
            elif rule_nums[x] == 5: # 5 - IF
                if in_str[ing[0]] == '1' and in_str[ing[1]] == '0':
                    TABLE_OUT[y] = '0'
            else: # 6 - IFF
                if (in_str[ing[0]] == '0' and in_str[ing[1]] == '1') or (in_str[ing[0]] == '1' and in_str[ing[1]] == '0'):
                    TABLE_OUT[y] = '0'

    rules = rules + "</ul>"

    correct = "[" + ", ".join(TABLE_OUT) + "]"
    data['correct_answers']['tt'] = correct

    data["params"]["question"] = rules
