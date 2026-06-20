import random 
import string
import math
from random import choice

def generate(data):
	Q1OPTIONS = ['''<p>A student's MIPS implementation returns a non-zero value even when the loop should not execute. Which test case(s) would help identify the source of the error?</p>
</pl-question-panel>
<pl-checkbox answers-name="idbug1" fixed-order='true' hide-letter-keys="true" hide-score-badge="true" partial-credit="each-answer">
  <pl-answer correct="false">1) Positive Array: <code>array = {1,2,3}</code>, <code>len = 3</code></pl-answer>
  <pl-answer correct="true">2) Empty Array: <code>array = {}</code>, <code>len = 0</code></pl-answer>
  <pl-answer correct="false">3) Mixed Sign Array: <code>array = {-2, 5, -1}</code>, <code>len = 3</code></pl-answer>
  <pl-answer correct="false">4) Zero Sum Array: <code>array = {3, -3}</code>, <code>len = 2</code></pl-answer>
</pl-checkbox>
<p></p>''', '''<p>A student’s MIPS implementation always returns 0, even when the array contains values. Which test case(s) would help identify the source of the error?</p>
</pl-question-panel>
<pl-checkbox answers-name="idbug2" fixed-order='true' hide-letter-keys="true" hide-score-badge="true" partial-credit="each-answer">
  <pl-answer correct="false">2) Empty Array: <code>array = {}</code>, <code>len = 0</code></pl-answer>
  <pl-answer correct="false">4) All Zero Array: <code>array = {0, 0, 0}</code>, <code>len = 3</code></pl-answer>
  <pl-answer correct="true">5) One Element Array: <code>array = {7}</code>, <code>len = 1</code></pl-answer>
  <pl-answer correct="false">6) Zero Sum Array: <code>array = {3, -3}</code>, <code>len = 2</code></pl-answer>
</pl-checkbox>
<p></p>''']
	q1option = random.choice(Q1OPTIONS)
	data['params']['q1'] = q1option

	Q2OPTIONS = ['''<p>A student reports the following observed behavior for the following test cases. Which test case(s) would help identify the source of the error?</p>
<ul>
  <li>Positive Array: <code>array = {1, 2, 3}</code>, <code>len = 3</code>; Output <code>sum = 3</code></li>
  <li>One Element Array: <code>array = {7}</code>, <code>len = 1</code>; Output <code>sum = 7</code></li>
  <li>Array Length and <code>len</code> Mismatch: <code>array = {0, 1, 3}</code>, <code>len = 2</code>; Output <code>sum = 1</code></li>
</ul>
</pl-question-panel>
<pl-checkbox answers-name="idbug3" fixed-order='true' hide-letter-keys="true" hide-score-badge="true" partial-credit="each-answer">
  <pl-answer correct="false">2) Empty Array: <code>array = {}</code>, <code>len = 0</code></pl-answer>
  <pl-answer correct="true">3) Mixed Sign Array: <code>array = {-2, 5, -1}</code>, <code>len = 3</pl-answer>
  <pl-answer correct="false">4) All Zero Array: <code>array = {0, 0, 0}</code>, <code>len = 3</code></pl-answer>
  <pl-answer correct="true">6) Zero Sum Array: <code>array = {3, -3}</code>, <code>len = 2</code></pl-answer>
</pl-checkbox>''', '''<p>A student reports the following observed behavior for the following test cases. Which test case(s) would help identify the source of the error?</p>
<ul>
  <li>Positive Array: <code>array = {1, 2, 3}</code>, <code>len = 3</code>; Output <code>sum = 3</code></li>
  <li>One Element Array: <code>array = {7}</code>, <code>len = 1</code>; Output <code>sum = 0</code></li>
</ul>
</pl-question-panel>
<pl-checkbox answers-name="idbug4" fixed-order='true' hide-letter-keys="true" hide-score-badge="true" partial-credit="each-answer">
  <pl-answer correct="false">2) Empty Array: <code>array = {}</code>, <code>len = 0</code></pl-answer>
  <pl-answer correct="true">3) Mixed Sign Array: <code>array = {-2, 5, -1}</code>, <code>len = 3</pl-answer>
  <pl-answer correct="false">4) All Zero Array: <code>array = {0, 0, 0}</code>, <code>len = 3</code></pl-answer>
  <pl-answer correct="true">6) Zero Sum Array: <code>array = {3, -3}</code>, <code>len = 2</code></pl-answer>
</pl-checkbox>''']
	q2option = random.choice(Q2OPTIONS)
	data['params']['q2'] = q2option