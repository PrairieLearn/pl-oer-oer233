# C Autograder
The purpose of this grader is to execute student supplied code in sandboxed environment and check if they match the test results.

**The core idea is that the student code is executed using an instructor supplied driver code and stdout is captured for grading purposes. The grading happens using an instructor supplied grading function. There is also an option to capture stdout from a solution and have it available in the grading function.**

## Developing Questions to Use the Autograder
Example Question: bitshifts/shiftWriting_c

### 1. Question Configuration
Configure the question to use the c_autograder in info.json. Example below:
```json
{
   "uuid": "02015c81-b14d-41c5-8e32-9574601f9bc7",
   "title": "C autograder with shifting question",
   "topic": "Bit Shift",
   "type": "v3",
   "gradingMethod": "External",
   "externalGradingOptions": {
       "enabled": true,
       "image": "cs233illinois/ubuntu20:c",
       "serverFilesCourse": ["C_autograder/"],
       "timeout": 30,
       "entrypoint": "/grade/serverFilesCourse/C_autograder/run.sh"
   }
}
```

### 2. Driver Program
Write a driver program for the code that executes the student code and prints out the results relevant for grading. This driver program should be placed in tests directory in the question folder.
Example driver code from bitshifts/shiftWriting_c:

```c
#include <stdio.h>      /* printf, NULL */
#include <stdint.h>
#include <stdlib.h>

uint32_t mask_me(uint32_t z);

int main(int argc, char* argv[]) {
    uint32_t z = strtoul(argv[1], NULL, 10);
    printf("%u", mask_me(z));
}
```

### 3. Skeleton files for students
Write code skeletons that student will be using for solution. The code skeletons can be in workspaces as well. Its a good practice to make sure that skeletons code can be compiled. Example skeleton from bitshifts/shiftWriting_c:

```c
#include<stdint.h>

uint32_t mask_me(uint32_t z){
  uint32_t output;

  // start your code here


  // stop your code here

  return output;
}

```

### 4. Submission mechanism for students
Create means for students to submit code. Both workspace and ```<pl-file-editor>``` element options can be used.
Workspace Example: Lab11.
```<pl-file-editor>``` Example: bitshifts/shiftWriting_c.

5) There are 2 options for supplying test parameters:
a. Create a dictionary with test parameters and put it in data['params']['tests'] (Demonstrated in shiftWriting_c).
b. Write one or more json files with test parameters and put the list of filenames in data['params']['tests'] (Demonstrated in lab11).
c. Mixing the two approaches (a and b) by having a list containing some filenames and some test parameter dictionaries should also possible but it is untested.

In all cases the test parameters are the same. The following example shows the available parameters:
```json
{
    "student files": ["cacheblock.cpp", "cacheconfig.cpp"],
    "grading function": "grade_trace_test",
    "make target" : "cachesim",
    "executable name" : "cachesim",
    "test name" : "Simulator Test ",
    "compilation flags": ["-Wall", "-Werror", "-Wno-unused-parameter", "-Wno-unused-private-field", "-std=c++11"],
    "points": 4,
    "tests":  [
        {
            "test args": ["gcc-trace", "gcc-trace-data", "1", "1", "1", "0", "0", "verbose"],
            "grading args": ["'sol_output/correctoutput_1.txt'"]
        },
        {
            "test args": ["gcc-trace", "gcc-trace-data", "1", "1", "1", "0", "1", "verbose"],
            "grading args": ["'sol_output/correctoutput_2.txt'"]
        }
    ]
}

```

Multiple tests that have some common parameters like submitted files or make target should be combined in one object. Common parameters are outside the tests list. The tests lists specifies the test arguments the grading arguments that differentiates each test.

### Explanation of options:
**student files (required)**: List of files submitted by the students.

**grading function (required)**: Name of the function that will be used for grading the test. More on format of the grading function in step 6.

**make target (required if Makefile is used to run tests)**: If you supply a Makefile to control the compilation and execution then make target for the test can be specified here. Example lab11.

**other files (required if Makefile is not used)**: Name of the driver code files that must e compiled with student code to produce executable. Example bitshifts/shiftWriting_c.

**points (required if points are not defined for every test in tests)**: The maximum points for each test. This parameter can be overridden in the tests list. It is best to define this if all tests have the same points.

**compilation flags (optional)**: used for compilation checks and compilation if make target is not specified. defaults to "--std=c++17".

**tests (required)**: A list that specifies the test arguments and the grading arguments for each test that share the common parameters supplied above.

**tests[i]["test args"] (required)**: This list is passed as command line arguments to the test executable. Each element in 'test args' list must be a string. This can be an empty list but it is still a required parameter. The executable is run and its stdout stream is captured.

**tests[i]["grading args"] (required)**: "grading args" is a list of arguments that are passed to the grading function in addition to the captured stdout. This can be an empty list but it is still a required parameter.

**tests[i]["points"] (optional)**: The maximum points for a test. If specified, this will override the common points value. Use this option if different points are required for each test. Example: lab11/part1.

**executable name (optional)**: default executable name is 'test' or the name of make target (if supplied). The only use of the executable name is debugging when you want to know which executable belonged to which test in PL job.

**test name (optional)**: Default test name is 'Test'. Helps to differentiate tests that come from different test configurations for the students. See lab11/part2 for example.

**solution files (optional) : NOT IMPLEMENTED.** A list of files containing correct implementation of the code. Executes the solution files exactly like student files and captures input for grading through comparison.

### 6. Grading
Create grade.py files in tests directory in the question. Define the grading function specified earlier. The first positional argument will be stdout from the test and rest of the arguments will be from the grading args for the test. Write grading logic here. Return a number between 0 and 1 for the score (Example bitshifts/shiftWriting_c). It is also possible to create formatted test result which will be appended to the final tests (Example lab11/part2).

### 7. Random Testing (Not implemented)
Random test generation during grading phase can be done when solution files are specified. A random seed will be generated that will be passed to the executable through command line. The driver program should use the seed to generate inputs. The same random seed will be passed to solution executable and student executable to get comparable outputs. When solution files are specified the grading function will receive student stdout, solution stdout, and the grading arguments from the test specification.  
