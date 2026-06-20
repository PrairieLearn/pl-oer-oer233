import random
import math

def generate(data):

  address = random.randint(1,4095)
  data['params']['address'] = "{0:#0{1}x}".format(address,5) #fixed-width hex as a string

  small_offset = address % 2
  small_index = (address // 2) % 8
  small_tag = address // 16

  data['correct_answers']['small_offset'] = "{0:01x}".format(small_offset)
  data['correct_answers']['small_index'] = "{0:01x}".format(small_index)
  data['correct_answers']['small_tag'] = "{0:02x}".format(small_tag)

  large_offset = address % 8
  large_index = (address // 8) % 32
  large_tag = address >> 8

  data['correct_answers']['large_offset'] = "{0:01x}".format(large_offset)
  data['correct_answers']['large_index'] = "{0:02x}".format(large_index)
  data['correct_answers']['large_tag'] = "{0:01x}".format(large_tag)

def parse(data):

  try:
    int(data['submitted_answers']['small_offset'],16)

  except ValueError:
    data['format_errors']['small_offset'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['small_offset'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['small_index'],16)

  except ValueError:
    data['format_errors']['small_index'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['small_index'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['small_tag'],16)

  except ValueError:
    data['format_errors']['small_tag'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['small_tag'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['large_offset'],16)

  except ValueError:
    data['format_errors']['large_offset'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['large_offset'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['large_index'],16)

  except ValueError:
    data['format_errors']['large_index'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['large_index'] = "Must be a hex string, cannot leave blank"

  try:
    int(data['submitted_answers']['large_tag'],16)

  except ValueError:
    data['format_errors']['large_tag'] = "Must be a hex string"
  except TypeError:
    data['format_errors']['large_tag'] = "Must be a hex string, cannot leave blank"



def grade(data):
  score = 0
  if int(data['submitted_answers']['small_offset'],16) == int(data['correct_answers']['small_offset'],16):
    score += 1
    data['partial_scores']['small_offset'] = {'score': 1}
  else:
    data['partial_scores']['small_offset'] = {'score': 0}

  if int(data['submitted_answers']['small_index'],16) == int(data['correct_answers']['small_index'],16):
    score += 1
    data['partial_scores']['small_index'] = {'score': 1}
  else:
    data['partial_scores']['small_index'] = {'score': 0}

  if int(data['submitted_answers']['small_tag'],16) == int(data['correct_answers']['small_tag'],16):
    score += 1
    data['partial_scores']['small_tag'] = {'score': 1}
  else:
    data['partial_scores']['small_tag'] = {'score': 0}

  if int(data['submitted_answers']['large_offset'],16) == int(data['correct_answers']['large_offset'],16):
    score += 1
    data['partial_scores']['large_offset'] = {'score': 1}
  else:
    data['partial_scores']['large_offset'] = {'score': 0}

  if int(data['submitted_answers']['large_index'],16) == int(data['correct_answers']['large_index'],16):
    score += 1
    data['partial_scores']['large_index'] = {'score': 1}
  else:
    data['partial_scores']['large_index'] = {'score': 0}

  if int(data['submitted_answers']['large_tag'],16) == int(data['correct_answers']['large_tag'],16):
    score += 1
    data['partial_scores']['large_tag'] = {'score': 1}
  else:
    data['partial_scores']['large_tag'] = {'score': 0}

  data['score'] = score / 6
