import random
import string
import math


def generate(data):
    addr = random.randint(0x00, 0x100100ff) * 4
    data["params"]["tostore"] = formatHex(addr)
    answers = [0x00] * 4
    for i in range(4):
        byte = addr /(256**(3-i))%256
        data["correct_answers"]["M" +
                                str(i) + "_final"] = formatHex2(int(byte))

    return data


def getRandom(limit):
    return random.randint(0, limit - 1)


def formatHex(hexVal):
    return "{0:#0{1}x}".format(hexVal, 10)


def formatHex2(hexVal):
    return "{0:#0{1}x}".format(hexVal, 4)