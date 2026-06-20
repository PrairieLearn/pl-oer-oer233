from test import Test, SequentialTest, TestCollection

TESTS = TestCollection(
    student_files=["register.v"],
    solution_files=["register_sol.v"],
    tests=[
        SequentialTest(
            name = "Register Test",
            description="Set register value only when enabled followed by asynchronous reset.",
            testbench="register_tb.v",
            points=5
        )
    ]
)

def grade():
    return TESTS.run_all()
