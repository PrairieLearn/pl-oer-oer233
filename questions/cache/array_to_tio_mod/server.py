import random
import math

def generate(data):

  # Generate cache parameters
  total_size_KB = random.randint(2,6)
  offset_size = random.randint(4,6)
  index_size = 10 + total_size_KB - offset_size
  tag_size = 32 - offset_size - index_size
  num_sets = 2**index_size
  block_size = 2**offset_size

  data['params']['cache_size'] = 2**total_size_KB
  data['params']['block_size'] = block_size

  data['correct_answers']['sets_and_blocks'] = num_sets * block_size
  data['correct_answers']['num_sets'] = num_sets
  data['correct_answers']['block_size'] = block_size
  data['correct_answers']['block_size2'] = block_size

  # Get base address for array
  address = 4097 * (2**16) + random.randint(0, 512) * 4
  data['params']['base_address'] = "{0:#0{1}x}".format(address, 10)

  # Choose type of array and elements
  data_size = 2**random.randint(0,2)
  if data_size == 1:
    data['params']['type'] = 'char'
  elif data_size == 2:
    data['params']['type'] = 'short'
  else:
    data['params']['type'] = 'int'

  elem1 = random.randint(10,80)
  elem2 = elem1 + random.randint(-6, -1)

  data['params']['elem1'] = elem1
  data['params']['elem2'] = elem2

  # Calculate address, tag, index, and offset for each element
  address_elem1 = address + elem1 * data_size
  address_elem2 = address + elem2 * data_size

  data['correct_answers']['elem1_address'] = hex(address_elem1)
  data['correct_answers']['elem2_address'] = hex(address_elem2)

  offset1 = address_elem1 % block_size
  data['correct_answers']['elem1_offset'] = hex(offset1)
  index1 = (address_elem1 // block_size) % num_sets
  data['correct_answers']['elem1_index'] = hex(index1)
  tag1 = address_elem1 // block_size // num_sets
  data['correct_answers']['elem1_tag'] = hex(tag1)

  offset2 = address_elem2 % block_size
  data['correct_answers']['elem2_offset'] = hex(offset2)
  index2 = (address_elem2 // block_size) % num_sets
  data['correct_answers']['elem2_index'] = hex(index2)
  tag2 = address_elem2 // block_size // num_sets
  data['correct_answers']['elem2_tag'] = hex(tag2)

  # Determine if there would be a hit for elem2 if elem1 was accessed first
  if index1 == index2 and tag1 == tag2:
    data['params']['hit'] = 'correct="true"'
  else:
    data['params']['hit'] = ''

  # Create list of other elements in same cache block as elem1
  elem_offset = offset1 // data_size
  num_elem_per_block = (block_size) // data_size

  elem_list = []
  for ii in range(num_elem_per_block):
    new_elem = elem1 - elem_offset + ii
    if new_elem != elem1 and new_elem != elem2 and new_elem < 100:
      elem_list.append(new_elem)

  data['correct_answers']['elem_list'] = elem_list
  #data['correct_answers']['extra_elem1'] = elem1
  #data['correct_answers']['extra_elem2'] = elem2
  return data

def parse(data):

  try:
    int(data['submitted_answers']['elem1_address'],16)

  except ValueError:
    data['format_errors']['elem1_address'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem1_address'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem2_address'],16)

  except ValueError:
    data['format_errors']['elem2_address'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem2_address'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem1_offset'],16)

  except ValueError:
    data['format_errors']['elem1_offset'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem1_offset'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem1_index'],16)

  except ValueError:
    data['format_errors']['elem1_index'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem1_index'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem1_tag'],16)

  except ValueError:
    data['format_errors']['elem1_tag'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem1_tag'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem2_offset'],16)

  except ValueError:
    data['format_errors']['elem2_offset'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem2_offset'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem2_index'],16)

  except ValueError:
    data['format_errors']['elem2_index'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem2_index'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['elem2_tag'],16)

  except ValueError:
    data['format_errors']['elem2_tag'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['elem2_tag'] = "Must be a hex string, cannot leave blank"


def grade(data):

  part1 = 0

  if int(data['submitted_answers']['elem1_address'],16) == int(data['correct_answers']['elem1_address'],16):
    part1 += 1
    data['partial_scores']['elem1_address'] = {'score': 1}
  else:
    data['partial_scores']['elem1_address'] = {'score': 0}

  if int(data['submitted_answers']['elem2_address'],16) == int(data['correct_answers']['elem2_address'],16):
    part1 += 1
    data['partial_scores']['elem2_address'] = {'score': 1}
  else:
    data['partial_scores']['elem2_address'] = {'score': 0}

  part1 = part1 / 2 * 0.25

  part2 = 0

  score = 0
  if int(data['submitted_answers']['elem1_offset'],16) == int(data['correct_answers']['elem1_offset'],16):
    part2 += 1
    data['partial_scores']['elem1_offset'] = {'score': 1}
  else:
    data['partial_scores']['elem1_offset'] = {'score': 0}

  if int(data['submitted_answers']['elem1_index'],16) == int(data['correct_answers']['elem1_index'],16):
    part2 += 1
    data['partial_scores']['elem1_index'] = {'score': 1}
  else:
    data['partial_scores']['elem1_index'] = {'score': 0}

  if int(data['submitted_answers']['elem1_tag'],16) == int(data['correct_answers']['elem1_tag'],16):
    part2 += 1
    data['partial_scores']['elem1_tag'] = {'score': 1}
  else:
    data['partial_scores']['elem1_tag'] = {'score': 0}

  if int(data['submitted_answers']['elem2_offset'],16) == int(data['correct_answers']['elem2_offset'],16):
    part2 += 1
    data['partial_scores']['elem2_offset'] = {'score': 1}
  else:
    data['partial_scores']['elem2_offset'] = {'score': 0}

  if int(data['submitted_answers']['elem2_index'],16) == int(data['correct_answers']['elem2_index'],16):
    part2 += 1
    data['partial_scores']['elem2_index'] = {'score': 1}
  else:
    data['partial_scores']['elem2_index'] = {'score': 0}

  if int(data['submitted_answers']['elem2_tag'],16) == int(data['correct_answers']['elem2_tag'],16):
    part2 += 1
    data['partial_scores']['elem2_tag'] = {'score': 1}
  else:
    data['partial_scores']['elem2_tag'] = {'score': 0}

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
