import random
import random

def diagnose_hc(landscape, start):
    current = start
    visited = set()

    while True:
        if current in visited:
            print(f"Terminated at state {current} with f={landscape[current]['value']}. Failure mode: ridge")
            return
        visited.add(current)

        neighbors = landscape[current]['neighbors']
        current_val = landscape[current]['value']

        better = [n for n in neighbors if landscape[n]['value'] > current_val]
        equal = [n for n in neighbors if landscape[n]['value'] == current_val]

        if better:
            current = random.choice(better)
        elif equal:
            current = random.choice(equal)
        else:
            print(f"Terminated at state {current} with f={current_val}. Failure mode: local maximum")
            return
landscape_local = {
    'A': {'value': 1, 'neighbors': ['B']},
    'B': {'value': 3, 'neighbors': ['A', 'C']},
    'C': {'value': 2, 'neighbors': ['B']}
}

landscape_plateau = {
    'A': {'value': 1, 'neighbors': ['B']},
    'B': {'value': 2, 'neighbors': ['A', 'C']},
    'C': {'value': 2, 'neighbors': ['B', 'D']},
    'D': {'value': 2, 'neighbors': ['C', 'E']},
    'E': {'value': 1, 'neighbors': ['D']}
}

landscape_ridge = {
    'A': {'value': 1, 'neighbors': ['B']},
    'B': {'value': 2, 'neighbors': ['A', 'C']},
    'C': {'value': 2, 'neighbors': ['B', 'D']},
    'D': {'value': 2, 'neighbors': ['C', 'B']}
}
diagnose_hc(landscape_local, 'A')
diagnose_hc(landscape_plateau, 'A')
diagnose_hc(landscape_ridge, 'A')

#part b
import random

def count_conflicts(board):
    n = len(board)
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):
            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def stochastic_hc_nqueens(board):
    n = len(board)
    current = board[:]
    current_conflicts = count_conflicts(current)

    while True:
        improved = False

        for _ in range(50):
            i, j = random.sample(range(n), 2)
            new_board = current[:]
            new_board[i], new_board[j] = new_board[j], new_board[i]
            new_conflicts = count_conflicts(new_board)

            if new_conflicts < current_conflicts:
                current = new_board
                current_conflicts = new_conflicts
                improved = True
                break

        if current_conflicts == 0:
            return current, True

        if not improved:
            return current, False

def solve_nqueens_rrhc(num_restarts):
    n = 8
    for restart in range(1, num_restarts + 1):
        board = list(range(n))
        random.shuffle(board)

        result, success = stochastic_hc_nqueens(board)

        if success:
            return result, restart

    return None, num_restarts

def print_board(board):
    n = len(board)
    for r in range(n):
        row = ""
        for c in range(n):
            if board[c] == r:
                row += "Q "
            else:
                row += ". "
        print(row)

solution, restarts = solve_nqueens_rrhc(100)

print("Restarts:", restarts)
print("Board:", solution)

if solution:
    print_board(solution)

#part c
import random

def run_experiment(k, trials=30):
    success = 0
    total_restarts = 0

    for _ in range(trials):
        solution, restarts = solve_nqueens_rrhc(k)
        if solution:
            success += 1
            total_restarts += restarts

    success_rate = success / trials
    avg_restarts = (total_restarts / success) if success > 0 else 0

    return success_rate, avg_restarts


ks = [5, 10, 25, 50, 100]

print("k | Success Rate | Avg Restarts to Solution")

results = []
for k in ks:
    sr, ar = run_experiment(k)
    results.append((k, sr, ar))
    print(k, "|", round(sr, 2), "|", round(ar, 2))