import random

def generate(data):
    A = [[random.randint(1, 5) for _ in range(3)] for _ in range(2)]
    B = [[random.randint(1, 5) for _ in range(2)] for _ in range(3)]
    for r in range(2):
        for c in range(3):
            data["params"][f"a{r}{c}"] = A[r][c]
    for r in range(3):
        for c in range(2):
            data["params"][f"b{r}{c}"] = B[r][c]
    C = [[0, 0], [0, 0]]
    for k in range(3):
        for i in range(2):
            for j in range(2):
                C[i][j] += A[i][k] * B[k][j]
                data["correct_answers"][f"c{k}_{i}{j}"] = C[i][j]
