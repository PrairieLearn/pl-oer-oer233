import random

def generate(data):
    sub = 0
    data['params']['cin'] = sub

    inputs = [sub]
    outputs = []
    A = []
    B = []
    Cin = [sub]
    Sum = []
    outputlocs = []

    for i in range(4):
        a = random.randint(0, 1)
        A.append(a)

        b = random.randint(0, 1)
        B.append(b)

        is_sub = not b if sub else b
        bprime = 1 if is_sub else 0

        sum_val = a + bprime + Cin[i]

        Sum.append(1 if (sum_val % 2) else 0)
        Cin.append(1 if (sum_val >= 2) else 0)

        data['params'][f'x{i + 1}'] = A[i]
        data['params'][f'y{i + 1}'] = B[i]

        data['correct_answers'][f's{i + 1}'] = str(Sum[i])

        if i != 3:
            data['correct_answers'][f'cin{i+2}'] = str(Cin[i + 1])
        else:
            data['correct_answers'][f'cout'] = str(Cin[i + 1])

    return data