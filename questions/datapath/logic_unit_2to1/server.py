import random
import string
import math
from random import choice


def rand_binary(n):
    input = ""
    temp = str(random.randint(0,1))
    for i in range(n):
        input+=temp
    return input

def generate(data):
  A = str(random.randint(0,1)) + str(random.randint(0,1))
  data["params"]["A"] = A
  B = str(random.randint(0,1)) + str(random.randint(0,1))
  data["params"]["B"] = B
  S = random.randint(0,1)
  data["params"]["S"] = str(S)

  functions = ['NOT', 'AND']

  if S == 0:
      data["params"]["gate"] = 'NOT'
      data["params"]["functions"] = 'NOT ' + A
      if(A == '00'):
          data["correct_answers"]["mux_out"] = '11'
          return data
      if(A == '01'):
          data["correct_answers"]["mux_out"] = '10'
          return data
      if(A == '10'):
          data["correct_answers"]["mux_out"] = '01'
          return data

      if(A == '11'):
          data["correct_answers"]["mux_out"] = '00'
          return data

  if (S == 1):
      data["params"]["gate"] = 'AND'
      data["params"]["functions"] = A + ' AND ' + B
      if(A == '00' and B == '00'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '00' and B == '01'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '00' and B == '10'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '00' and B == '11'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '01' and B == '00'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '01' and B == '01'):
          data["correct_answers"]["mux_out"] = '01'
          return data
      if(A == '01' and B == '10'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '01' and B == '11'):
          data["correct_answers"]["mux_out"] = '01'
          return data
      if(A == '10' and B == '00'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '10' and B == '01'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '10' and B == '10'):
          data["correct_answers"]["mux_out"] = '10'
          return data
      if(A == '10' and B == '11'):
          data["correct_answers"]["mux_out"] = '10'
          return data
      if(A == '11' and B == '00'):
          data["correct_answers"]["mux_out"] = '00'
          return data
      if(A == '11' and B == '01'):
          data["correct_answers"]["mux_out"] = '01'
          return data
      if(A == '11' and B == '10'):
          data["correct_answers"]["mux_out"] = '10'
          return data
      if(A == '11' and B == '11'):
          data["correct_answers"]["mux_out"] = '11'
          return data
