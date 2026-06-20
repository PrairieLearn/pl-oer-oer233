import random
from math import ceil
from cachesim.utility_functions import grade_hex_answers, parse_hex_answers

def generate(data):

  # Generate cache parameters
  total_size_KB = 3 # random.randint(2,6)
  block_size = 5 # random.randint(4,6)

  data['params']['cache_size'] = 2**total_size_KB
  data['params']['block_size'] = 2**block_size

  # direct-mapped
  index_size1 = 10 + total_size_KB - block_size
  tag_size1 = 32 - block_size - index_size1

  index_digits1 = ceil(index_size1 / 4)
  tag_digits1 = ceil(tag_size1 / 4)

  # 2-way
  index_size2 = 10 + total_size_KB - block_size - 1
  tag_size2 = 32 - block_size - index_size2

  index_digits2 = ceil(index_size2 / 4)
  tag_digits2 = ceil(tag_size2 / 4)

  # 8-way
  index_size8 = 10 + total_size_KB - block_size - 3
  tag_size8 = 32 - block_size - index_size8

  index_digits8 = ceil(index_size8 / 4)
  tag_digits8 = ceil(tag_size8 / 4)

  # Get base addresses for arrays
  address_signal = 4369 * (2**16) + 12
  data['params']['base_signal'] = "{0:#0{1}x}".format(address_signal, 10)

  address_filter = address_signal + 1024 * 6 - 12
  data['params']['base_filter'] = "{0:#0{1}x}".format(address_filter, 10)
  data['params']['1_filter'] = "{0:#0{1}x}".format(address_filter+4, 10)

  address_output = address_filter + 1024 * 10 + 8
  data['params']['base_output'] = "{0:#0{1}x}".format(address_output, 10)
  data['params']['1_output'] = "{0:#0{1}x}".format(address_output+4, 10)


  data['correct_answers']['dsignal0_0_tag'] = '{0:0{1}X}'.format(address_signal//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['dsignal0_1_tag'] = '{0:0{1}X}'.format(address_signal//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['dfilter0_tag'] = '{0:0{1}X}'.format(address_filter//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['doutput0_0_tag'] = '{0:0{1}X}'.format(address_output//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['doutput0_1_tag'] = '{0:0{1}X}'.format(address_output//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['dfilter1_tag'] = '{0:0{1}X}'.format((address_filter+4)//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['doutput1_0_tag'] = '{0:0{1}X}'.format((address_output+4)//(2**(index_size1+block_size)), tag_digits1)
  data['correct_answers']['doutput1_1_tag'] = '{0:0{1}X}'.format((address_output+4)//(2**(index_size1+block_size)), tag_digits1)

  data['correct_answers']['dsignal0_0_index'] = '{0:0{1}X}'.format(address_signal//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['dsignal0_1_index'] = '{0:0{1}X}'.format(address_signal//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['dfilter0_index'] = '{0:0{1}X}'.format(address_filter//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['doutput0_0_index'] = '{0:0{1}X}'.format(address_output//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['doutput0_1_index'] = '{0:0{1}X}'.format(address_output//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['dfilter1_index'] = '{0:0{1}X}'.format((address_filter+4)//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['doutput1_0_index'] = '{0:0{1}X}'.format((address_output+4)//32%(2**(index_size1)), index_digits1)
  data['correct_answers']['doutput1_1_index'] = '{0:0{1}X}'.format((address_output+4)//32%(2**(index_size1)), index_digits1)

  data['correct_answers']['dsignal0_0_offset'] = '{0:0{1}X}'.format(address_signal%32, 2)
  data['correct_answers']['dsignal0_1_offset'] = '{0:0{1}X}'.format(address_signal%32, 2)
  data['correct_answers']['dfilter0_offset'] = '{0:0{1}X}'.format(address_filter%32, 2)
  data['correct_answers']['doutput0_0_offset'] = '{0:0{1}X}'.format(address_output%32, 2)
  data['correct_answers']['doutput0_1_offset'] = '{0:0{1}X}'.format(address_output%32, 2)
  data['correct_answers']['dfilter1_offset'] = '{0:0{1}X}'.format((address_filter+4)%32, 2)
  data['correct_answers']['doutput1_0_offset'] = '{0:0{1}X}'.format((address_output+4)%32, 2)
  data['correct_answers']['doutput1_1_offset'] = '{0:0{1}X}'.format((address_output+4)%32, 2)

  data['correct_answers']['1signal0_0_tag'] = '{0:0{1}X}'.format(address_signal//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1signal0_1_tag'] = '{0:0{1}X}'.format(address_signal//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1filter0_tag'] = '{0:0{1}X}'.format(address_filter//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1output0_0_tag'] = '{0:0{1}X}'.format(address_output//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1output0_1_tag'] = '{0:0{1}X}'.format(address_output//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1filter1_tag'] = '{0:0{1}X}'.format((address_filter+4)//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1output1_0_tag'] = '{0:0{1}X}'.format((address_output+4)//(2**(index_size2+block_size)), tag_digits2)
  data['correct_answers']['1output1_1_tag'] = '{0:0{1}X}'.format((address_output+4)//(2**(index_size2+block_size)), tag_digits2)

  data['correct_answers']['1signal0_0_index'] = '{0:0{1}X}'.format(address_signal//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1signal0_1_index'] = '{0:0{1}X}'.format(address_signal//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1filter0_index'] = '{0:0{1}X}'.format(address_filter//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1output0_0_index'] = '{0:0{1}X}'.format(address_output//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1output0_1_index'] = '{0:0{1}X}'.format(address_output//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1filter1_index'] = '{0:0{1}X}'.format((address_filter+4)//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1output1_0_index'] = '{0:0{1}X}'.format((address_output+4)//32%(2**(index_size2)), index_digits2)
  data['correct_answers']['1output1_1_index'] = '{0:0{1}X}'.format((address_output+4)//32%(2**(index_size2)), index_digits2)

  data['correct_answers']['1signal0_0_offset'] = '{0:0{1}X}'.format(address_signal%32, 2)
  data['correct_answers']['1signal0_1_offset'] = '{0:0{1}X}'.format(address_signal%32, 2)
  data['correct_answers']['1filter0_offset'] = '{0:0{1}X}'.format(address_filter%32, 2)
  data['correct_answers']['1output0_0_offset'] = '{0:0{1}X}'.format(address_output%32, 2)
  data['correct_answers']['1output0_1_offset'] = '{0:0{1}X}'.format(address_output%32, 2)
  data['correct_answers']['1filter1_offset'] = '{0:0{1}X}'.format((address_filter+4)%32, 2)
  data['correct_answers']['1output1_0_offset'] = '{0:0{1}X}'.format((address_output+4)%32, 2)
  data['correct_answers']['1output1_1_offset'] = '{0:0{1}X}'.format((address_output+4)%32, 2)

  return data


'''
def grade(data):

  part1 = 0
  part1 += data['partial_scores']['tag']['score']
  part1 += data['partial_scores']['index']['score']
  part1 += data['partial_scores']['offset']['score']

  part1 = part1 / 3 * 0.25

  part2 = 0

  part2 += data['partial_scores']['elem2_tag']['score']
  part2 += data['partial_scores']['elem2_index']['score']
  part2 += data['partial_scores']['elem2_offset']['score']
  part2 += data['partial_scores']['elem1_tag']['score']
  part2 += data['partial_scores']['elem1_index']['score']
  part2 += data['partial_scores']['elem1_offset']['score']

  part2 = part2 / 6 * 0.25

  part3 = data['partial_scores']['access_facts']['score']
  part3 = part3 * 0.25

  part4 = 0
  extra_elem1 = data['submitted_answers']['extra_elem1']
  extra_elem2 = data['submitted_answers']['extra_elem2']

  elem_list = data['correct_answers']['elem_list']

  if extra_elem1 != extra_elem2:
    if extra_elem1 == data['params']['elem1'] or extra_elem1 == data['params']['elem2']:
      data['partial_scores']['extra_elem1'] = {'score': 0} # ['score'] = 0
      data['partial_scores']['extra_elem1']['feedback'] = 'Please do not enter one of the original elements'
    elif extra_elem1 in elem_list:
      data['partial_scores']['extra_elem1'] = {'score': 1} # ['score'] = 1
      part4 += 1
    else:
      data['partial_scores']['extra_elem1'] = {'score': 0} # ['score'] = 0

    if extra_elem2 == data['params']['elem1'] or extra_elem2 == data['params']['elem2']:
      data['partial_scores']['extra_elem2'] = {'score': 0} # ['score'] = 0
      data['partial_scores']['extra_elem1']['feedback'] = 'Please do not enter one of the original elements'
    elif extra_elem2 in elem_list:
      data['partial_scores']['extra_elem2'] = {'score': 1} # ['score'] = 1
      part4 += 1
    else:
      data['partial_scores']['extra_elem2'] = {'score': 0} # ['score'] = 0
  else:
    data['partial_scores']['extra_elem1'] = {'score': 0} # ['score'] = 0
    data['partial_scores']['extra_elem2'] = {'score': 0} # ['score'] = 0
    data['partial_scores']['extra_elem1']['feedback'] = 'Please enter two different elements'

  part4 = part4 / 2 * 0.25

  data['score'] = part1 + part2 + part3 + part4

  return data
'''

def parse(data):
    parse_hex_answers(data)

def grade(data):
    score, total = grade_hex_answers(data)

    for i in range(8):
        score += data['partial_scores']['selection' + str(i)]['score']
        score += data['partial_scores']['1selection' + str(i)]['score']
        total += 2

        del data['partial_scores']['selection' + str(i)]
        del data['partial_scores']['1selection' + str(i)]

    data['score'] = score / total
