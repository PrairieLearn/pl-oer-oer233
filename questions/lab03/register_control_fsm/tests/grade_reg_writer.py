from test import Test, SequentialTest, TestCollection
from json import load

TESTS = TestCollection(
    test_files=["arraySortCheck_lib.v", "register_sol.v"],
    student_files=["reg_writer.v"],
    solution_files=["reg_writer_sol.v"],
    tests=[
        SequentialTest(
            name="Register Writer Test 1",
            description="Test 1",
            testbench="write_up_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 2",
            description="Test 2",
            testbench="write_down_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 3",
            description="Test 3",
            testbench="subsequent_runs_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 4",
            description="Test 4",
            testbench="simple_reset_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 5",
            description="Test 5",
            testbench="complex_reset_tb.v",
            points=3,
        ),
    ]
)


def grade():
    return TESTS.run_all()
