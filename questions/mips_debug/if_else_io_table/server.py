import random 
import string
import math
from random import choice

def parse(data):
  try: 
    int(data['submitted_answers']['arg0_1'])
  except:
    data['format_errors']['arg0_1'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['arg1_1'])
  except:
    data['format_errors']['arg1_1'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['arg0_2'])
  except:
    data['format_errors']['arg0_2'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['arg1_2'])
  except:
    data['format_errors']['arg1_2'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['arg0_3'])
  except:
    data['format_errors']['arg0_3'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['arg1_3'])
  except:
    data['format_errors']['arg1_3'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['return1'])
  except:
    data['format_errors']['return1'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['return2'])
  except:
    data['format_errors']['return2'] = 'Answer must be an integer'
  try: 
    int(data['submitted_answers']['return3'])
  except:
    data['format_errors']['return3'] = 'Answer must be an integer'

def grade(data):
  branches = [False, False, False]

  feedback = ""
  output_score = 0
  for ii in range(3):
    test_case = data['submitted_answers'][f'name{ii+1}']
    data['partial_scores'][f'name{ii+1}'] = {'score': None}
    return_val = 0
    arg0 = int(data['submitted_answers'][f'arg0_{ii+1}'])
    arg1 = int(data['submitted_answers'][f'arg1_{ii+1}'])
    data['partial_scores'][f'arg0_{ii+1}'] = {'score': None}
    data['partial_scores'][f'arg1_{ii+1}'] = {'score': None}
    if arg0 > 5:
      branches[0] = True
      arg1 = 5
      return_val = arg0 * arg0 * arg1
    elif arg1 < 10:
      branches[1] = True
      return_val = arg1
    else:
      branches[2] = True

      return_val = arg0 * arg0 * arg1 * 2

    if return_val == int(data['submitted_answers'][f'return{ii+1}']):
      feedback += f'<li>Your output for test case "{test_case}" is correct</li>'
      output_score += 1
    else:
      feedback += f'<li>Your output for test case "{test_case}" does not match the inputs</li>'
    data['partial_scores'][f'return{ii+1}'] = {'score': None}

  coverage_score = 0
  for ii in range(3):
    if branches[ii]:
      coverage_score += 1
    else:
      if ii == 0:
        feedback += f'<li>You do not have a test case for the <code>if</code> condition.'
      elif ii == 1:
        feedback += f'<li>You do not have a test case for the <code>else if</code> condition.'
      else:
        feedback += f'<li>You do not have a test case for the <code>else</code> condition.'

  if coverage_score == 3:
    feedback += f'<li>You have covered all branches of the conditional statements</li>'


  score = (coverage_score*2 + output_score) / 9

  data['params']['feedback'] = feedback
  data['score'] = score
  return data 