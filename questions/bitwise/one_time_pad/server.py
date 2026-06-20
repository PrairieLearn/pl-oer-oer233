import random 
import string
import math
from random import choice

def generate(data): 
  # generate random message (m) and keys (k0, k1)

  m_ascii = random.choice(string.ascii_letters)
  m_dec = ord(m_ascii)
  # m_dec = random.randint(0,255)
  k0_dec = random.randint(0,127)
  k1_dec = k0_dec
  while k1_dec == k0_dec:
    k1_dec = random.randint(0,127)

  # generate 8-bit strings to show student
  data["params"]["message_ascii"] = m_ascii
  data["params"]["message"] = '{0:08b}'.format(m_dec)
  data["params"]["k0"] = '{0:08b}'.format(k0_dec)
  data["params"]["k1"] = '{0:08b}'.format(k1_dec)

  #perform one-time pads
  em0 = m_dec ^ k0_dec
  em1 = m_dec ^ k1_dec

  #data["correct_answers"]["em0"] = '{0:08b}'.format(em0)
  data["params"]["em0"] = '{0:08b}'.format(em0)
  data["correct_answers"]["em1"] = '{0:08b}'.format(em1)

  #various "decrypted" messages
  data["correct_answers"]["m00"] = '{0:08b}'.format(m_dec)
  data["correct_answers"]["m11"] = '{0:08b}'.format(m_dec)

  m01 = m_dec ^ k1_dec ^ k0_dec

  data["correct_answers"]["m01"] = '{0:08b}'.format(m01)
  data["correct_answers"]["m10"] = '{0:08b}'.format(m01)

  return data 
 