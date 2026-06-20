from test import Test, SequentialTest, TestCollection
from json import load

TESTS = TestCollection(
    test_files=["arraySortCheck_lib.v", "register_sol.v"],
    student_files=["reg_writer.v"],
    solution_files=["reg_writer_sol.v"],
    tests=[
        SequentialTest(
            name="Register Writer Test 1",
            description="Set registers 8, 9, 10, 11 and 12.",
            testbench="write_up_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 2",
            description="Set registers 8, 7, 6, 5 and 4.",
            testbench="write_down_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 3",
            description="Set register 8, 7, 6, 5, and 4. Then set registers 8, 9, 10, 11 and 12. No reset between runs.",
            testbench="subsequent_runs_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 4",
            description="Reset FSM immediately after the start of the run.",
            testbench="simple_reset_tb.v",
            points=3,
        ),
        SequentialTest(
            name="Register Writer Test 5",
            description="Reset FSM after a register setting run is complete.",
            testbench="complex_reset_tb.v",
            points=3,
        ),
    ]
)


def grade():
    return TESTS.run_all()
