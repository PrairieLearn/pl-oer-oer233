from math import log2, ceil
from random import randint

def get_random_address(addr_bits, trailing_zeros = 0, minimum_value = 0):
    maximum = 2**(addr_bits - trailing_zeros) - 1
    return convert_to_hex(randint(minimum_value, maximum) * (2**trailing_zeros), addr_bits)

def convert_to_hex(number, bits):
    hex_digits = ceil(bits / 4)
    return '0x' + format(number, '0%dX' % hex_digits)

def getTypeSize(Ctype):
    if Ctype in ['double', 'long long']:
        return 8
    elif Ctype in ['int', 'float']:
        return 4;
    elif Ctype in [ 'short']:
        return 2;
    elif Ctype in ['char']:
        return 1;
    else:
        raise Exception("Invalid Type : " + Ctype, Ctype)

def scoreAccessesAndMissesPart(answer, correct_answer, message, caption):
    tolerances = [0.02, 0.05, 0.10, 0.20, 0.30]
    credit = [1, 0.98, 0.9, 2/3,  1/3]
    score = 0
    for i in range(len(tolerances)):
        if (answer >= (1 - tolerances[i]) * correct_answer) and (answer <= (1 + tolerances[i]) * correct_answer):
            score = credit[i]
            break

    if score >= 0.99:
        message = message + caption + ': Correct: 1\n'
    elif score > 0:
        message = message + caption + ": Partial credit added to total score.\n"
    else:
        message = message + caption + ': Incorrect: 0\n'
    return score, message

def scoreAddressSequence(data, sequenceLength, message):
    ## Part A:
    score = 0;

    if sequenceLength != 0:
        message = message + 'Address Sequence: \n\nAddress\t\tScore\n'

    for i in range(sequenceLength):
        answer = data["submitted_answers"]["addr" + str(i)].strip()
        if answer.startswith('0x') or answer.startswith('0X'):
            answer = answer[2:].strip()

        # grade here
        if answer.upper() == data["correct_answers"]["addr" + str(i)].upper():
            score = score + 0.5
            data["partial_scores"]["addr" + str(i)] = {'score': 1}
        else:
            data["partial_scores"]["addr" + str(i)] = {'score': 0}

        message = message + data["submitted_answers"]["addr" + str(i)].strip() + '\t\t' + str(data["partial_scores"]["addr" + str(i)]['score'] ) + '\n'

        if data["params"]["hit" + str(i)] == "true":
            if data["submitted_answers"]["selection" + str(i)] == 'a':
                score = score + 0.5
        else:  # miss
            if data["submitted_answers"]["selection" + str(i)] == 'b':
                score = score + 0.5

    if score != sequenceLength:
        message = message + '\nAt least one address, hit or miss selection is incorrect. Partial credit added in total.\n'
        for i in range(sequenceLength):
            data["partial_scores"]["selection" + str(i)] = {'score': 0}
    else:
        message = message + '\nAll addresses, hit or miss selecttions are correct.\n'

    message = message + '\n\n'
    return score, message

def scoreAccessesAndMissesPart_tolerance(answer, correct_answer, message, caption, tolerances = [0.05]):
    credit = [1]
    score = 0

    for i in range(len(tolerances)):
        variance = max(tolerances[i] * correct_answer, 0.01)
        high = correct_answer + variance
        low = correct_answer - variance
        if (answer >= low and answer <= high):
            score = credit[i]
            break

    if score >= 0.99:
        message = message + caption + ': Correct: 1\n'
    elif score > 0.01:
        message = message + caption + ": Partial credit added to total score.\n"
    else:
        message = message + caption + ': Incorrect: 0\n'
    return score, message

def printAddressSequence(data, sequenceLength, message):
    if sequenceLength != 0:
        message += 'Address Sequence: \n\nAddress\t\t\tHit/Miss\n'

    for i in range(sequenceLength):
        message += data["correct_answers"]["addr" + str(i)].strip() + '\t\t'
        if data["params"]["hit" + str(i)] == "true":
            message += 'Hit\n'
        else:  # miss
            message += 'Miss\n'

    message += '\n\n'
    return message



def scoreAccessesAndMissesPart_basic(answer, correct_answer):
    message = ''
    caption = ''
    tolerances = [0.02, 0.05, 0.10, 0.20, 0.30]
    credit = [1, 0.98, 0.9, 2/3,  1/3]
    score = 0
    for i in range(len(tolerances)):
        if (answer >= (1 - tolerances[i]) * correct_answer) and (answer <= (1 + tolerances[i]) * correct_answer):
            score = credit[i]
            break

    if score >= 0.99:
        message = message + caption + ': Correct: 1\n'
    elif score > 0:
        message = message + caption + ": Partial credit added to total score.\n"
    else:
        message = message + caption + ': Incorrect: 0\n'
    return score

def scoreAddressSequence_basic(data, sequenceLength):
    ## Part A:
    score = 0;
    message = ''
    caption = ''

    if sequenceLength != 0:
        message = message + 'Address Sequence: \n\nAddress\t\tScore\n'

    for i in range(sequenceLength):
        answer = data["submitted_answers"]["addr" + str(i)].strip()
        if answer.startswith('0x') or answer.startswith('0X'):
            answer = answer[2:].strip()

        # grade here
        if answer.upper() == data["correct_answers"]["addr" + str(i)].upper():
            score = score + 0.5
            data["partial_scores"]["addr" + str(i)] = {'score': 1}
        else:
            data["partial_scores"]["addr" + str(i)] = {'score': 0}

        message = message + data["submitted_answers"]["addr" + str(i)].strip() + '\t\t' + str(data["partial_scores"]["addr" + str(i)]['score'] ) + '\n'

        if data["params"]["hit" + str(i)] == "true":
            if data["submitted_answers"]["selection" + str(i)] == 'a':
                score = score + 0.5
        else:  # miss
            if data["submitted_answers"]["selection" + str(i)] == 'b':
                score = score + 0.5

    if score != sequenceLength:
        message = message + '\nAt least one address, hit or miss selection is incorrect. Partial credit added in total.\n'
        for i in range(sequenceLength):
            data["partial_scores"]["selection" + str(i)] = {'score': 0}
    else:
        message = message + '\nAll addresses, hit or miss selecttions are correct.\n'

    message = message + '\n\n'
    return data, score

def grade_hex_answers(data):
    hex_fields = []

    for k in data["correct_answers"]:
        try:
            int(data["correct_answers"][k],16)
            hex_fields.append(k)
        except:
            None

    total = 0
    score = 0
    for k in hex_fields:
        total += 1
        if int(data['submitted_answers'][k].strip(),16) == int(data['correct_answers'][k],16):
            score += 1
            data['partial_scores'][k] = {'score': 1}
        else:
            data['partial_scores'][k] = {'score': 0}

    return score, total

def parse_hex_answers(data):
    hex_fields = []

    for k in data["correct_answers"]:
        try:
            int(data["correct_answers"][k],16)
            hex_fields.append(k)
        except:
            None

    for k in hex_fields:
        try:
            int(data['submitted_answers'][k].strip(),16)
        except ValueError:
            data['format_errors'][k] = "Must be a hex string"
        except TypeError:
            data['format_errors'][k] = "Must be a hex string, cannot leave blank"
        except AttributeError:
            data['format_errors'][k] = "Must be a hex string, cannot leave blank"

class CacheConfig:
    def __init__(self, size, bsize, asso, addrbits):
        self.size = size
        self.bsize = bsize
        self.asso = asso
        self.addrbits = addrbits

        # checks to verify cache configuration may be added here.

    def get_num_block_offset_bits(self):
        return int(log2(self.bsize))

    def get_num_index_bits(self):
        return int(log2((self.size / self.asso)/ self.bsize))

    def get_num_tag_bits(self):
        return int(self.addrbits - self.get_num_index_bits() - self.get_num_block_offset_bits())

    def parse_address(self, addr, base = 16):
        addr = int(addr, base)
        number_of_sets = (self.size // self.asso) // self.bsize
        offset = convert_to_hex(addr % self.bsize, self.get_num_block_offset_bits())[2:]
        index = convert_to_hex((addr // self.bsize) % number_of_sets, self.get_num_index_bits())[2:]
        tag = convert_to_hex(addr // (number_of_sets * self.bsize), self.get_num_tag_bits())[2:]
        return tag, index, offset
