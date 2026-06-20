# Verilog Grading System

## Overview
This new verilog grading system was designed to simplify the process of grading labs where long stretches of verilog output are being compared, as well as offer much better, fairer feedback to students in the form of unit tests and much more informative grade reports.

The old grading system used a single massive test bench, and gave no information on what it was testing and wasn't very detailed in explaining what went wrong.
In the sample below, it's really hard to understand why this student received 22.0/30.0

Compare this (old grade report):
```text
yolo reader: 22.0 / 30.0
			*Passed test: Y correctly detected
			*Passed test: Y correctly detected
			*Failed test: O not detected
			*Failed test: L not detected
			*Failed test: L not detected
			*Failed test: O not detected
			*Passed test: Y correctly detected
			*Passed test: Y correctly detected
			*Passed test: O correctly detected
			*Passed test: O correctly detected
			*Passed test: L correctly detected
			*Passed test: L correctly detected
```

to this (showing both incorrect detections and false positives):
```text
	iluv reader: 34.66 / 30.0
			*Passed test: Basic I Detection Word Version
				*I correctly detected on 1 cycles.
				1.00/1.00 points
			*Passed test: Basic L Detection
				*L correctly detected on 1 cycles.
				1.00/1.00 points
			*Passed test: Basic U Detection
				*U correctly detected on 1 cycles.
				1.00/1.00 points
			*Partially passed test: Basic I LU U Detection 
				*I correctly detected on 6 cycles.
				*L correctly detected on 6 cycles.
				*U correctly detected on 6 cycles.
				*U falsely detected on 1 cycles.
				5.68/6.00 points
			*Partially passed test: I LU U Stress Test 
				*I correctly detected on 6 cycles.
				*I not detected on 4 cycles.
				*L correctly detected on 6 cycles.
				*L not detected on 4 cycles.
				*U correctly detected on 6 cycles.
				*U not detected on 4 cycles.
				9.60/16.00 points
			*Passed test: I LU U Restart
				*I correctly detected on 2 cycles.
				*L correctly detected on 2 cycles.
				*U correctly detected on 2 cycles.
				5.00/5.00 points
			*Passed test: Basic V Detection
				*V correctly detected on 1 cycles.
				1.00/1.00 points
			*Partially passed test: Basic I LUV U Detection 
				*V correctly detected on 6 cycles.
				*V falsely detected on 1 cycles.
				2.57/3.00 points
			*Partially passed test: I LUV U Stress Test 
				*V correctly detected on 6 cycles.
				*V not detected on 4 cycles.
				4.80/8.00 points
			*Passed test: I LUV U Restart
				*V correctly detected on 2 cycles.
				3.00/3.00 points
```

Currently, only sequential verilog is supported.
For example, in Lab 4, students are supposed to fire toggle a binary output signal at the right time depending on input.
The basic premise is that all you need to autograde a verilog lab is a test bench and a solution.
The solution will generate the correct output and the autograder will compare the output with the student's output, no hardcoding needed.

This system also treats the lab as a classification problem, ie the student needs to classify each time as 1 or 0.
The advantage of this is that the machine learning field has spent considerable time developing methods for evaluating the accuracy of a classifier.
Previously, the autograder was using pretty much an arbitrary system that had to be tuned differently for each lab for rewarding correct detections and punishing false detections.
By using classifier evaluation techniques, we can determine much more accurately how good a student's classifier is.

## Grading a new lab
Like the rest of the labs that are on the new (post Shoaib revamp) autograding API, grading scripts should be in the tests folder of the lab, and the rest of the files, such as the test benches and the solutions, should be in the files folder.

### The test bench
There aren't too many requirements for the test bench, but it must produce output in csv format to stdout.
You need:

* a column labeled "time"

* at least one other column of output that needs to be checked. The name of this column is student facing.
For example, if I named a column "L", the autograder would say "L correctly detected on 5 cycles" or something similar.

* columns that should not be graded, but must still be monitored, should be excluded from the header row, and commented out in the monitor call (see example below).

The time column is mandatory; this is necessary for matching the solution output with the student output.
Since verilog doesn't always print, a student's output could print at different times than the solution, so we join (database style join) the student's output to the solution's output on the time column, filling in 0s where the student does not produce output.

```verilog
$display("time,I,L,U");
   $monitor("%t,%d,%d,%d #,%d restart=%x bits=%b",
            $time, I, L, U, V, restart, bits);
```

In the code sample above, the display call creates the first row of the csv, the header row.
The monitor statement then records one csv row for each time any of the monitored outputs change.
In csv format, the hashtag marks the beginning of a comment.
Because in Lab 4, we need to check for output every time the bits, restart, or any of the letters change, we monitor those.
However, only the letters are graded, so in the format string, ```restart=%x``` and ```bits=%b``` appear after the hashtag; the autograder will ignore them.
Put another way, we only have restart and bits there because we want to force verilog to print every time bits and restart change, not just the letters we're grading.

### Solution file
This is straightforward. 
Labs should already have a solution if things didn't go horribly wrong.
The solution should have the same name as the student file we're trying to test, eg if the student was supposed to make an I reader in ```i_reader.v```, then the solution should also be called ```i_reader.v``` and placed in the files folder.

### Grade script
The grading script is the easiest part.
Like Shoaib's MIPS grading system, we use a TestCollection of tests.
Each test's name should correspond to its test bench; the autograder will lowercase your test name, replace spaces with underscores, and add "_tb.v" after the name to figure out which test bench to use.
The name of the test is student facing, so make it something informative.

```python
TESTS = TestCollection(
    test_files=[],
    student_files=["i_reader.v"],
    tests=[
        SequentialTest(
            name="Basic I Detection",
            points=2,
        ),
        SequentialTest(
            name="Advanced I Detection",
            points=3,
        ),
        SequentialTest(
            name="I Stress Test",
            points=10,
        ),
        SequentialTest(
            name="I Restart",
            points=5,
        ),
    ]
)
```

The python file test.py contains the full details of the constructors.
```student_files``` contains a list of files that are present both in our files and the student directory, which generally would be the files we're testing.
```test_files``` contains a list of files that we should only take our version of.
There is no need to include your test benches here since they will be included automatically based on the name of each sequential test.
Each test must take a name (that corresponds to its test bench, as described above), and a point value.
Tests can also have their own list of student files and test files.

### How does scoring work?
Advantages of this scoring system:

* Humans don't need to assign points to how much each cycle is worth

* More fair: a wider range of scores is generated by this system

* Unit based: Previously, scores were given based on performance on a single, massive test bench, resulting in very low scores if something happened to go wrong in the beginning

* Empirically, far fewer complaints per capita were made about lab scores compared to previous years

This system doesn't rely on any manual determination of how much each correctly detected signal, false detected signal, etc is worth.
Instead, it takes the minimum of the precision, recall, and specificity.
Each of those metrics is a value between 0 and 1.
This metric is then multiplied with the point value of the test.
If we're testing multiple signals, then each signal is treated separately and the points are divided among each signal equally.
Precision is the positive predictive value of a classifier, while recall is the sensitivity or hit rate of the classifier.
Specificity is the negative predictive value of a classifier.
In short, recall is a measure of how good your classifier is at detecting what you're trying to detect, while precision and specificity try to guard against false positives in different ways.
See [Wikipedia](https://en.wikipedia.org/wiki/Precision_and_recall) for a full description of these metrics.

Example scenarios:

* A student's output perfectly matches that of the solution. Recall, specificity, and precision are all 1.0. 
The student gets full points.

* A basic L detection tries to test two L detections, but most of the time, L output should be 0. 
The student just decides to output 0 the entire time.
While specificity will be high, both precision and recall will be 0.

* Similarly, the student could decide to spam all 1 the entire time. 
In this case, precision will be really low and specificity will be 0.
The old grading system subtracted a fixed number of points for each false positives.
Thus, it was possible on short test benches for spamming 1 to give points.

