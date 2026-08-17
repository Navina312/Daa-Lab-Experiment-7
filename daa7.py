import matplotlib.pyplot as plt


# ---------------------------------------------------------
# Check whether placing a queen is safe
# ---------------------------------------------------------
def is_safe(board, row, col):

    for prev_row in range(row):

        placed = board[prev_row]

        # Same column
        if placed == col:
            return False

        # Same diagonal
        if abs(prev_row - row) == abs(placed - col):
            return False

    return True


# ---------------------------------------------------------
# Solve N-Queens using Backtracking
# ---------------------------------------------------------
def solve_n_queens(n):

    board = [-1] * n
    solutions = []
    backtrack_count = [0]

    def backtrack(row):

        # All queens successfully placed
        if row == n:
            solutions.append(board[:])
            return

        # Try every column
        for col in range(n):

            if is_safe(board, row, col):

                board[row] = col

                backtrack(row + 1)

                # Undo the placement
                board[row] = -1

                # Count backtracking attempts
                backtrack_count[0] += 1

    backtrack(0)

    return solutions, backtrack_count[0]


# ---------------------------------------------------------
# Display Chess Board
# ---------------------------------------------------------
def display_board(solution, n):

    print(" +" + "---+" * n)

    for row in range(n):

        print(" |", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print(" +" + "---+" * n)


# ---------------------------------------------------------
# Main Program
# ---------------------------------------------------------

n_values = [4, 6, 8]

solution_counts = []
backtrack_counts = []

for n in n_values:

    solutions, backtracks = solve_n_queens(n)

    solution_counts.append(len(solutions))
    backtrack_counts.append(backtracks)

    print("\n" + "=" * 50)
    print(f"N = {n}")
    print("=" * 50)

    print(f"Number of solutions : {len(solutions)}")
    print(f"Backtracking count  : {backtracks}")

    # Show all solutions only for N = 4
    if n == 4:

        print(f"\nAll solutions for {n}-Queens:")

        for i, sol in enumerate(solutions, 1):

            print(f"\nSolution {i}: {sol}")

            display_board(sol, n)


# ---------------------------------------------------------
# GRAPH 1: Number of Solutions
# ---------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(n_values, solution_counts)

plt.xlabel("Number of Queens (N)")
plt.ylabel("Number of Solutions")
plt.title("N-Queens: Number of Solutions")

plt.xticks(n_values)

for x, y in zip(n_values, solution_counts):
    plt.text(x, y, str(y), ha="center", va="bottom")

plt.tight_layout()
plt.show()


# ---------------------------------------------------------
# GRAPH 2: Backtracking Count
# ---------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    n_values,
    backtrack_counts,
    marker="o",
    linewidth=2
)

plt.xlabel("Number of Queens (N)")
plt.ylabel("Backtracking Count")
plt.title("N-Queens: Backtracking Growth")

plt.xticks(n_values)
plt.grid(True)

for x, y in zip(n_values, backtrack_counts):
    plt.text(x, y, str(y), ha="center", va="bottom")

plt.tight_layout()
plt.show()


# ---------------------------------------------------------
# GRAPH 3: Solutions vs Backtracking
# ---------------------------------------------------------

plt.figure(figsize=(9, 5))

x = range(len(n_values))

width = 0.35

plt.bar(
    [i - width / 2 for i in x],
    solution_counts,
    width=width,
    label="Solutions"
)

plt.bar(
    [i + width / 2 for i in x],
    backtrack_counts,
    width=width,
    label="Backtracks"
)

plt.xlabel("Number of Queens (N)")
plt.ylabel("Count")
plt.title("N-Queens: Solutions vs Backtracking")

plt.xticks(x, n_values)

plt.legend()

plt.tight_layout()
plt.show()