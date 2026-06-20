from random import randint

def getBinaryString(len): # change name to binaryString after all are merged
    b = ''

    for i in range(len):
        b = b + str(randint(0,1))

    return b

def hammingDistance(b1, b2):
    distance = 0

    for i in range(len(b1)):
        if (b1[i] != b2[i]):
            distance = distance + 1

    return distance

def ones(n):
    ones = 0;
    for i in range(len(n)):
        if (n[i] == "1"):
            ones = ones + 1

    return ones

def parity_string(parity_bit, bitstring, all_labels):
    paritystr = str(parity_bit) + "'s parity = ";
    parity = 0;
    for i in range(len(bitstring)):
        if ((i+1) & parity_bit):
            paritystr = paritystr + all_labels[i] + "(" + bitstring[i] + ") + ";
            parity = parity + int(bitstring[i]);

    return paritystr[:-2] + "= " + str(parity % 2);

def matrix_mul(matrix, vec):
    result = [];
    for i in range(len(matrix)):
        temp = 0;
        for j in range(len(vec)):
            temp = temp + matrix[i][j] * vec[j];

        result.append(temp % 2);

    return result

def getWrongBits(n):
    components = []
    i = 1
    while (n != 0):
        if (n & i):
            components.append("p" + str(i))
            n = n - i

        i = 2*i

    if (len(components) > 2):
        components[len(components) - 1] = "and " + components[len(components) - 1]

    wrong_bits = ', '.join(components)

    if len(components) > 1:
        return ("bits " + wrong_bits + " are")
    else:
        return ("bit " + wrong_bits + " is")
