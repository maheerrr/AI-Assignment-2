#Q2
#part a 
import random
landscape_q2 = [5, 8, 6, 12, 9, 7, 17, 14, 10, 6, 19, 15, 11, 8]
def first_choice_hc(landscape, start):
    current = start
    path = [current]

    while True:
        curr_val = landscape[current]
        moved = False

        if current > 0 and landscape[current - 1] > curr_val:
            current = current - 1
            path.append(current)
            moved = True

        if not moved and current < len(landscape) - 1 and landscape[current + 1] > curr_val:
            current = current + 1
            path.append(current)
            moved = True

        if not moved:
            break

    return path, current

def stochastic_hc(landscape, start):
    current = start
    path = [current]

    while True:
        curr_val = landscape[current]
        better = []

        if current > 0 and landscape[current - 1] > curr_val:
            better.append(current - 1)

        if current < len(landscape) - 1 and landscape[current + 1] > curr_val:
            better.append(current + 1)

        if not better:
            break

        current = random.choice(better)
        path.append(current)

    return path, current

def random_restart_hc(landscape, num_restarts, variant='first_choice'):
    best_state = None
    best_value = float('-inf')
    all_results = []

    for r in range(num_restarts):
        start = random.randint(0, len(landscape) - 1)

        if variant == 'first_choice':
            path, terminal = first_choice_hc(landscape, start)
        else:
            path, terminal = stochastic_hc(landscape, start)

        value = landscape[terminal]
        all_results.append((start, terminal, path))

        if value > best_value:
            best_value = value
            best_state = terminal

    return best_state, best_value, all_results

def find_local_maxima(landscape):
    maxima = []
    for i in range(len(landscape)):
        left = landscape[i - 1] if i > 0 else float('-inf')
        right = landscape[i + 1] if i < len(landscape) - 1 else float('-inf')

        if landscape[i] > left and landscape[i] > right:
            maxima.append(i)
    return maxima

def run_part_a():
    print("Local Maxima:", find_local_maxima(landscape_q2))

    for variant in ['first_choice', 'stochastic']:
        print(f"\n=== {variant.upper()} ===")

        best_state, best_value, results = random_restart_hc(landscape_q2, 20, variant)

        print("Restart | Start | Terminal | Value | Global Max?")
        print("------------------------------------------------")

        for i, (start, terminal, path) in enumerate(results):
            val = landscape_q2[terminal]
            is_global = "Yes" if terminal == 10 else "No"
            print(f"{i+1:<7} | {start:<5} | {terminal:<8} | {val:<5} | {is_global}")
run_part_a()

#part b
def run_part_b():
    restart_values = [1, 3, 5, 10, 20]
    trials = 100
    print("\n=== Empirical Probabilities ===")
    print("n | Probability")
    print("----------------")
    for n in restart_values:
        success = 0

        for _ in range(trials):
            best_state, _, _ = random_restart_hc(landscape_q2, n, 'first_choice')
            if best_state == 10:
                success += 1

        prob = success / trials
        print(f"{n:<2}| {prob:.2f}")

run_part_b()
#part c
landscape_plateau_q2 = [5, 8, 6, 12, 9, 7, 17, 17, 10, 6, 19, 15, 11, 8]


def rrhc_with_plateau(landscape, num_restarts):
    plateau_count = 0
    success = 0

    for _ in range(num_restarts):
        start = random.randint(0, len(landscape) - 1)
        _, terminal = first_choice_hc(landscape, start)

        if terminal in [6, 7]:
            plateau_count += 1

        if terminal == 10:
            success += 1

    return plateau_count, success


def run_part_c():
    trials = 100

    before = 0
    after = 0

    for _ in range(trials):
        _, s1 = rrhc_with_plateau(landscape_q2, 20)
        _, s2 = rrhc_with_plateau(landscape_plateau_q2, 20)

        if s1 > 0:
            before += 1
        if s2 > 0:
            after += 1

    print("\n=== Plateau Comparison ===")
    print("Before Plateau:", before / trials)
    print("After Plateau:", after / trials)


run_part_c()