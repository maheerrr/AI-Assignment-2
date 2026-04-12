#Q1 - Section A
#part a
import random
def first_choice_hc(landscape, start):
    current = start
    path = [current]

    while True:
        curr_val = landscape[current - 1]
        if current > 1:
            left = current - 1
            if landscape[left - 1] > curr_val:
                current = left
                path.append(current)
                continue

        if current < len(landscape):
            right = current + 1
            if landscape[right - 1] > curr_val:
                current = right
                path.append(current)
                continue
        break

    return path, current

def stochastic_hc(landscape, start):
    current = start
    path = [current]

    while True:
        curr_val = landscape[current - 1]
        neighbours = []
        if current > 1:
            left = current - 1
            if landscape[left - 1] > curr_val:
                neighbours.append(left)
        if current < len(landscape):
            right = current + 1
            if landscape[right - 1] > curr_val:
                neighbours.append(right)

        if not neighbours:
            break
        current = random.choice(neighbours)
        path.append(current)
    return path, current

def main():
    landscape = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]

    print("Start | Algorithm       | Path                | Terminal | Steps")
    print("----------------------------------------------------------------------")

    for start in range(1, 13):
        path_fc, term_fc = first_choice_hc(landscape, start)
        print(f"{start:<5} | First-Choice HC | {str(path_fc):<20} | {term_fc:<8} | {len(path_fc)-1}")
        path_st, term_st = stochastic_hc(landscape, start)
        print(f"{start:<5} | Stochastic HC   | {str(path_st):<20} | {term_st:<8} | {len(path_st)-1}")

main()

#part b - through code
def count_global_reaches():
    landscape = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]
    fc_count = 0
    st_count = 0
    for start in range(1, 13):
        _, fc_term = first_choice_hc(landscape, start)
        _, st_term = stochastic_hc(landscape, start)
        if fc_term == 11:
            fc_count += 1
        if st_term == 11:
            st_count += 1

    print("\n=== Global Maximum Count (State 11) ===")
    print("Algorithm       | Count")
    print("------------------------")
    print(f"First-Choice HC | {fc_count}")
    print(f"Stochastic HC   | {st_count}")

def find_differences():
    landscape = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]
    print("\n=== States with Different Outcomes ===")

    for start in range(1, 13):
        _, fc_term = first_choice_hc(landscape, start)
        _, st_term = stochastic_hc(landscape, start)
        if fc_term != st_term:
            print(f"Start {start}: FC → {fc_term}, Stochastic → {st_term}")

def stochastic_experiment():
    landscape = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]
    trials = 50
    reach_11 = 0
    for _ in range(trials):
        _, term = stochastic_hc(landscape, 4)
        if term == 11:
            reach_11 += 1
    percentage = (reach_11 / trials) * 100

    print("\n=== Stochastic HC from s=4 (50 runs) ===")
    print(f"Reached 11: {reach_11} times")
    print(f"Percentage: {percentage:.2f}%")

count_global_reaches()
find_differences()
stochastic_experiment()

#part c
import random

landscape = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]

landscape_plateau = [4, 9, 6, 11, 15, 15, 15, 7, 13, 5, 16, 12]


def first_choice_hc_plateau(landscape, start):
    current = start
    path = [current]

    while True:
        curr_val = landscape[current - 1]
        left_equal = False
        right_equal = False

        if current > 1:
            left = current - 1
            if landscape[left - 1] > curr_val:
                current = left
                path.append(current)
                continue
            elif landscape[left - 1] == curr_val:
                left_equal = True

        if current < len(landscape):
            right = current + 1
            if landscape[right - 1] > curr_val:
                current = right
                path.append(current)
                continue
            elif landscape[right - 1] == curr_val:
                right_equal = True

        if left_equal or right_equal:
            print(f"Plateau detected at state {current}")

        break

    return path, current


def stochastic_hc_plateau(landscape, start):
    current = start
    path = [current]
    while True:
        curr_val = landscape[current - 1]
        better = []
        equal = []
        if current > 1:
            left = current - 1
            if landscape[left - 1] > curr_val:
                better.append(left)
            elif landscape[left - 1] == curr_val:
                equal.append(left)
        if current < len(landscape):
            right = current + 1
            if landscape[right - 1] > curr_val:
                better.append(right)
            elif landscape[right - 1] == curr_val:
                equal.append(right)
        if better:
            current = random.choice(better)
            path.append(current)
        else:
            if equal:
                print(f"Plateau detected at state {current}")
            break

    return path, current

def first_choice_sideways(landscape, start, max_sideways=10):
    current = start
    path = [current]
    sideways = 0

    while True:
        curr_val = landscape[current - 1]
        moved = False
        if current > 1:
            left = current - 1
            if landscape[left - 1] > curr_val:
                current = left
                path.append(current)
                sideways = 0
                moved = True
                continue
            elif landscape[left - 1] == curr_val and sideways < max_sideways:
                current = left
                path.append(current)
                sideways += 1
                moved = True
                continue

        if current < len(landscape):
            right = current + 1
            if landscape[right - 1] > curr_val:
                current = right
                path.append(current)
                sideways = 0
                moved = True
                continue
            elif landscape[right - 1] == curr_val and sideways < max_sideways:
                current = right
                path.append(current)
                sideways += 1
                moved = True
                continue

        if not moved:
            break

    return path, current

def stochastic_sideways(landscape, start, max_sideways=10):
    current = start
    path = [current]
    sideways = 0
    while True:
        curr_val = landscape[current - 1]
        better = []
        equal = []
        if current > 1:
            left = current - 1
            if landscape[left - 1] > curr_val:
                better.append(left)
            elif landscape[left - 1] == curr_val:
                equal.append(left)

        if current < len(landscape):
            right = current + 1
            if landscape[right - 1] > curr_val:
                better.append(right)
            elif landscape[right - 1] == curr_val:
                equal.append(right)

        if better:
            current = random.choice(better)
            sideways = 0
        elif equal and sideways < max_sideways:
            current = random.choice(equal)
            sideways += 1
        else:
            break

        path.append(current)

    return path, current


def run_analysis():
    fc_stuck = 0
    st_stuck = 0
    fc_side_success = 0
    st_side_success = 0
    for start in range(1, 13):
        _, fc_term = first_choice_hc_plateau(landscape_plateau, start)
        _, st_term = stochastic_hc_plateau(landscape_plateau, start)
        if fc_term in [5, 6, 7]:
            fc_stuck += 1
        if st_term in [5, 6, 7]:
            st_stuck += 1

        _, fc_side = first_choice_sideways(landscape_plateau, start)
        _, st_side = stochastic_sideways(landscape_plateau, start)

        if fc_side == 11:
            fc_side_success += 1
        if st_side == 11:
            st_side_success += 1

    print("\n=== Plateau Results ===")
    print(f"First-Choice stuck on plateau: {fc_stuck}")
    print(f"Stochastic stuck on plateau: {st_stuck}")

    print("\n=== After Sideways Moves ===")
    print(f"First-Choice reaching 11: {fc_side_success}")
    print(f"Stochastic reaching 11: {st_side_success}")
run_analysis()