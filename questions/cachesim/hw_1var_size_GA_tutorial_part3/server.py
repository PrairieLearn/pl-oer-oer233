
def generate(data):

####################################################################################
# C CODE
    # randomly choose a type
    type = 'char'
    # the given C code
    c_code = '''
#define N 1000
%s A[%s], total = 0;
for (int j = 0 ; j < N ; j ++) {
    for (int i = 0 ; i < %s ; i ++) {
        total += A[i];
    }
}'''

    data["params"]["code"] = c_code % (type, 'SIZE', 'SIZE')

####################################################################################
# PART A
    data['params']['cache1'] = [
        {"tags": [""],"valid": ["0"],"blocks": [["",""]]},
        {"tags": [""],"valid": ["0"],"blocks": [["",""]]},
        {"tags": [""],"valid": ["0"],"blocks": [["",""]]},
        {"tags": [""],"valid": ["0"],"blocks": [["",""]]}
    ]

    data['correct_answers']['cache1'] = [
        {"tags": ["0x2222001"],"valid": ["1"],"blocks": [["4","5"]]},
        {"tags": ["0x2222001"],"valid": ["1"],"blocks": [["6","7"]]},
        {"tags": ["0x2222001"],"valid": ["1"],"blocks": [["8","9"]]},
        {"tags": ["0x2222001"],"valid": ["1"],"blocks": [["10","11"]]}
    ]
####################################################################################
# PART B

    data['params']['cache2'] = data['params']['cache1']
    data['correct_answers']['cache2'] = data['correct_answers']['cache1']

# ####################################################################################
# # PART C

    data['params']['cache3'] = data['params']['cache1']
    data['correct_answers']['cache3'] = data['correct_answers']['cache1']

####################################################################################
    return data
