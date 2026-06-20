import random
import string
import math

def generate(data):
    addr = random.randint(0x30000000,0x7ffffff0)
    addr = addr & 0x7fffffff4

    data['params']['addr'] = "{0:#0{1}x}".format(addr, 10)
    typearray = ['int','char']
    typechoice = typearray[random.randint(0,1)]

    if typechoice == 'int':
        length = random.randint(3,4)
        c_code = 'int array[' + str(length) + '] = {'
        length = length * 4
    else:
        length = random.randint(3,9)
        c_code = 'char array[' + str(length) + '] = {'

    len_reg = 16
    final_data = []
    for ii in range(len_reg):
        #data['params']['addr'+str(ii)] = "{0:#0{1}x}".format(addr, 10)
        addr += 1
        if ii < length:
            if typechoice == 'int':
                if ii % 4 == 0:
                    array_element = random.randint(1,15)
                    if ii < length - 5:
                        c_code += str(array_element) + ', '
                    else:
                        c_code += str(array_element)
                    final_data.append("{0:#0{1}x}".format(array_element, 4))
                else:
                    final_data.append('0x00')
            else:
                array_element = random.randint(1,15)
                if ii < length - 1:
                    c_code += str(array_element) + ', '
                else:
                    c_code += str(array_element)
                final_data.append("{0:#0{1}x}".format(array_element, 4))
        else:
            final_data.append('0x00')

    data['correct_answers']['data_mem'] = final_data

    c_code += '};'
    data['params']['c_code'] = c_code

    return data