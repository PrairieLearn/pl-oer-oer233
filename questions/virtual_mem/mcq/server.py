import random

def generate(data):

    questions = [
    {"prompt": "Select the false statement from the following statements, or if they are all true then select 'All of the statements are true'.", 
        "nTrue": 1, "nFalse": 3, 
    "trueAnswers": ["In a multi-level page table, there are more first-level page tables than second-level page tables."],
        "falseAnswers": ["Processors include a special-purpose register that holds the memory address of the page table.", 
        "When a multi-level page table is used, the virtual page number is broken into pieces, and each piece is used to index a different level of the page table.", 
        "If a virtual address is evenly divisable by 16, then its corresponding physical address must be divisble by 16.", 
        "All of the statements are true."], 
    "explanation": "In a multi-level page table, there is only 1 first-level page table."},
    {"prompt": "Select the false statement from the following statements, or if they are all true then select 'All of the statements are true'.", 
        "nTrue": 1, "nFalse": 3, 
    "trueAnswers": ["Virtual memory provides security between programs by making sure that no two programs use the same virtual addresses."],
        "falseAnswers": ["Virtual memory uses indirection to allow pages of a program's memory to be migrated between physical memory and disk.", 
        "Virtual memory systems always use a write-back policy to minimize the number of I/O accesses performed.", 
        "All of the statements are true."], 
    "explanation": "Virtual memory provides security by making sure programs use different subsets of the the physical address space."},
    {"prompt": "Select the false statement from the following statements, or if they are all true then select 'All of the statements are true'.", 
        "nTrue": 1, "nFalse": 4, 
    "trueAnswers": ["All of the statements are true."],
        "falseAnswers": ["A program's virtual addresses can be mapped to physical memory, disk, or nothing at all.", 
        "Multi-level page tables are used because they are more space efficient than monolithic page tables for most programs.", 
        "Translation look-aside buffers (TLBs) are caches that hold virtual address to physical address translations.", 
        "Virtual memory systems rely on high levels of spatial and temporal locality to be efficient."]},
    {"prompt": "Select the false statement from the following statements, or if they are all true then select 'All of the statements are true'.", 
        "nTrue": 1, "nFalse": 4, 
    "trueAnswers": ["Multi-level page tables are used accelerate the time to perform a page table lookup."],
        "falseAnswers": ["Cache accesses typically use physical addresses (i.e., cache access is after address translation).", 
        "Typically each process has its own page table.", 
        "Page tables are stored so that only the operating system has permission to write them.", 
        "All of the statements are true."],
    "explanation": "Multi-level page tables are actually slower to perform look ups than a hypothetical single-level page table, but they use up memory only proportionally with the amount of memory used by the process."},
    {"prompt": "Select the false statement from the following statements, or if they are all true then select 'All of the statements are true'.", 
        "nTrue": 1, "nFalse": 3, 
    "trueAnswers": ["All of the statements are true."],
        "falseAnswers": ["A multi-level page table can be larger than the monolithic equivalent.", 
        "Processors include a special purpose register that holds the address in memory of the page table.", 
        "When a multi-level page table is used, the virtual page number is broken into pieces, and each piece is used to index a different level of the page table.", 
        "If a virtual address is evenly divisable by 16, then its corresponding physical address must be divisble by 16."], 
    "explanation": ""},
    {"prompt": "Select the false statement from the following statements, or if they are all true then select 'All of the statements are true'.", 
        "nTrue": 1, "nFalse": 3, 
    "trueAnswers": ["If a virtual address is evenly divisable by 24, then its corresponding physical address must be divisble by 24."],
        "falseAnswers": ["Typically each process has its own page table.", 
        "Processors include a special purpose register that holds the address in memory of the page table.", 
        "When a multi-level page table is used, the virtual page number is broken into pieces, and each piece is used to index a different level of the page table.", 
        "All of the statements are true."], 
    "explanation": "Assume 4KB pages.  Assuming M,N are integers, M mod 24 == 0 does not imply ((4096 * N) + (M mod 4096)) mod 24 == 0.  (N is the Physical Page Number, and M mod 4096 is the page offset.)"}
    ]

    question = random.choice(questions)

    data['params']['prompt'] = question['prompt']
    data['params']['explanation'] = question.get('explanation')

    correct = random.choice(question['trueAnswers'])
    html_element = f'<pl-multiple-choice answers-name="mcq" weight="1"><pl-answer correct="true">{correct}</pl-answer>'

    for ii in range(question['nFalse']):
        incorrect = question['falseAnswers'][ii]
        html_element += f'<pl-answer correct="false">{incorrect}</pl-answer>'

    html_element += '</pl-multiple-choice>'

    data['params']['element'] = html_element
