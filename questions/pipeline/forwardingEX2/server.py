import random
import string
import math
import numpy as np

def generate(data):
  data['correct_answers']['forwardA0'] = '10'
  data['correct_answers']['forwardB0'] = '01'
  data['correct_answers']['forwardC0'] = '0'

  data['correct_answers']['forwardA1'] = '00'
  data['correct_answers']['forwardB1'] = '01'
  data['correct_answers']['forwardC1'] = '0'

  data['correct_answers']['forwardA2'] = '10'
  data['correct_answers']['forwardB2'] = '00'
  data['correct_answers']['forwardC2'] = '0'

  data['correct_answers']['forwardA3'] = '00'
  data['correct_answers']['forwardB3'] = '10'
  data['correct_answers']['forwardC3'] = '0'

  data['correct_answers']['forwardA4'] = '01'
  data['correct_answers']['forwardB4'] = '00'
  data['correct_answers']['forwardC4'] = '1'
  return data