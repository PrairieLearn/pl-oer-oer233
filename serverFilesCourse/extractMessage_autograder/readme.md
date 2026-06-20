# C Autograder
The purpose of this grader is to execute student supplied code in sandboxed environment and check if they match the test results.

## Developing Questions to Use the Autograder
Example Question: shiftWriting_c

1) Configure the question to use the c_autograder in info.json. Example below:
```json
{
    "uuid":"02015c81-b14d-41c5-8e32-9574601f9bc7",
    "title":"C autograder with shifting question",
    "topic":"Bit Shift",
    "type":"v3",
    "gradingMethod":"External",
    "externalGradingOptions":{
        "enabled":true,
        "image":"suleman23/ubuntu18-cs233:clang6",
        "serverFilesCourse":[
            "C_autograder/"
        ],
        "timeout":30,
        "entrypoint":"/grade/serverFilesCourse/C_autograder/run.sh"
    }
}
```



 2) Write code skeleton to be used for question. Place it in <question dir>/tests folder. Example: for question shiftWriting_c, code skeleton file question.cpp is place in folder shiftWriting_c/tests. The code skeleton should be compilable. An example skeleton is shown below:

```c
#include<stdint.h>

uint32_t mask_me(uint32_t z){
    uint32_t output;
    // start your code here


    // stop your code here

    return output;
}
```

3) There are 2 options for supplying tests:
a. Create a python dictionary and put it in data['params']['tests'] (Demonstrated in shiftWriting_c)
b. Write a json file named tests.json and put this in <question dir>/tests directory.

In both case the following json file illustrates the format:
```json
[
    {
        "input": [1273432212],
        "output": 12451840
    },
    {
        "input": [360578922],
	"output": 5701632
    },
    {
	"input": [1633309884],
	"output": 1376256
    }
]
```
The example define 3 cases. "input" is a list because functions can take multiple inputs. There can be only one output therefor output is a single value. The number of inputs should be consistent with the code.

And that's it. The rest is your question specific code.
