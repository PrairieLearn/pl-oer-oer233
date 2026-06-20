import random 
import string
import math
from random import choice

def grade(data):

  data['partial_scores']['iotable-4a']['weight'] = 0.34
  data['partial_scores']['iotable-4b']['weight'] = 0.33
  data['partial_scores']['iotable-4c']['weight'] = 0.33

  score = 0
  weights = 0
  for key in data['partial_scores']:
    score += data['partial_scores'][key]['score'] * data['partial_scores'][key]['weight']
    weights += data['partial_scores'][key]['weight']
  data['score'] = score/weights
  return data 