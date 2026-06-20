import random 
import string
import math
from random import choice

def generate(data):
	Q1OPTIONS = ['''<h4>Scenario 1</h4>
<p>Test case: <code>array = {1, 2, 3};</code> <code>len = 3;</code></p>

<p>Output: Function returned the value 0. Which line of code is the most likely source of the error? Explain.</p>

<pl-hide-in-panel answer="true">
<p><pl-file-editor
    file-name="test_case1.txt" 
    ace-mode="ace/mode/plain_text"
>
</pl-file-editor></p>''', '''<h4>Scenario 1</h4>
<p>Test case: <code>array = {7};</code> <code>len = 1;</code></p>

<p>Output: Function returned the value 0. Which line of code is the most likely source of the error? Explain.</p>

<pl-hide-in-panel answer="true">
<p><pl-file-editor
    file-name="test_case2.txt" 
    ace-mode="ace/mode/plain_text"
>
</pl-file-editor></p>''']
	q1option = random.choice(Q1OPTIONS)
	data['params']['q1'] = q1option

	Q2OPTIONS = ['''<h4>Scenario 2</h4>
<p>Output: Returned -1000 regardless of test case. Student claims they initialized sum to 0. Which line of code is the most likely source of the error? Explain.</p>

<pl-hide-in-panel answer="true">
<p><pl-file-editor
    file-name="test_case3.txt" 
    ace-mode="ace/mode/plain_text"
>
</pl-file-editor></p>
''', '''<h4>Scenario 2</h4>
<p>Test case: <code>array = {1, 2, 3};</code> <code>len = 3;</code></p>

<p>Output: Function returned the value 5. Which line of code is the most likely source of the error? Explain.</p>

<pl-hide-in-panel answer="true">
<p><pl-file-editor
    file-name="test_case4.txt" 
    ace-mode="ace/mode/plain_text"
>
</pl-file-editor></p>
''']
	q2option = random.choice(Q2OPTIONS)
	data['params']['q2'] = q2option