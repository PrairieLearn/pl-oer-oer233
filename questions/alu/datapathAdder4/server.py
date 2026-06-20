import random

def generate(data):
    sub = random.randint(0, 1)
    data['params']['cin'] = sub

    A = []
    B = []
    Cin = [sub]
    S = []

    # note: arrays are filled from left (LSB) to right (MSB)
    for i in range(0, 4):
        a = random.randint(0, 1)
        b = random.randint(0, 1)

        A.append(a)
        B.append(b)

        xor_result = not b if sub else b
        bprime = 1 if xor_result else 0
        sum_result = a + bprime + Cin[i]

        S.append(1 if sum_result % 2 else 0)
        Cin.append(1 if sum_result >= 2 else 0)

        data['params'][f'x{i + 1}'] = A[i]
        data['params'][f'y{i + 1}'] = B[i]

        data['correct_answers'][f's{i + 1}'] = str(S[i])

        if i != 3:
            data['correct_answers'][f'cin{i+2}'] = str(Cin[i + 1])
        else:
            data['correct_answers'][f'cout'] = str(Cin[i + 1])


    return data