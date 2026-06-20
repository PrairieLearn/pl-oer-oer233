import random 
import string
import math

def grade(data): 
  partial_scores = data['partial_scores']['order-numbers']
  if partial_scores['feedback'] != "" and partial_scores['feedback'][:24] == "Your answer is incorrect":
    partial_scores['feedback'] = partial_scores['feedback'][:92]

  return data