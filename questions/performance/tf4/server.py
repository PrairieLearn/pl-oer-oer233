import random

def generate(data):

    questions = [
       {"prompt": "Caches must have a number of blocks that is a power of 2.", 
        "answer": False, 
        "explanation": "While the number of sets is generally a power of 2, the cache associativity doesn't need to be a power of 2."}, 
       {"prompt": "Implementing LRU on a direct-mapped cache only requires a single bit per set.", 
        "answer": False, 
        "explanation": "Direct mapped caches don't need any bits to implement LRU."}, 
       {"prompt": "It takes 2 bits per set to keep track of LRU on a 4-way set associative cache.", 
        "answer": False, 
        "explanation": "To maintain LRU for 4-way set associative caches, we need to track 4! (4 factorial) possible orderings, which requires 4*3*2*1 = 24 encodings.  Since 5 bits can encode 32 things, it is sufficient, where 4 bits' 16 encodings are not."}, 
       {"prompt": "In a fully-associative cache, a pair of adjacent memory blocks will not map to the same set. ", 
        "answer": False, 
        "explanation": "In a fully-associative cache, there is only 1 set, so all blocks map to the same set."}, 
       {"prompt": "As long as a cache is not fully-associative, a pair of adjacent memory blocks will not map to the same set.", 
        "answer": True, 
        "explanation": "Adjacent memory blocks always map to adjacent sets, as long as there is more than one set."}
    ]

    question = random.choice(questions)

    data['params']['prompt'] = question['prompt']
    data['params']['explanation'] = question.get('explanation')

    html_element = f'<pl-multiple-choice answers-name="mcq" weight="1" order="fixed">'

    if question['answer']:
        html_element += '<pl-answer correct="true">True</pl-answer><pl-answer correct="false">False</pl-answer>'
    else:
        html_element += '<pl-answer correct="false">True</pl-answer><pl-answer correct="true">False</pl-answer>'        

    html_element += '</pl-multiple-choice>'

    data['params']['element'] = html_element
