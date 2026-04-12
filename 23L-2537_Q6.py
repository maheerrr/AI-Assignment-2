#Q6 - section C
#part a 
import random
demands = [
    12,45,23,67,34,19,
    56,38,72,15,49,61,
    27,83,41,55,30,77,
    64,18,52,39,71,26,
    44,91,33,58,22,85,
    16,69,47,74,31,53
]
TOTAL_ZONES = 36
DRIVERS = 10
SUPPLY_PENALTY = 5
def fitness(state, demands):
    total_demand = sum(demands[i] for i in state)
    penalty = SUPPLY_PENALTY * DRIVERS
    return total_demand - penalty

def get_neighbours(state):
    neighbours = []
    all_zones = set(range(TOTAL_ZONES))
    unused_zones = all_zones - state

    for remove_zone in state:
        for add_zone in unused_zones:
            new_state = state.copy()
            new_state.remove(remove_zone)
            new_state.add(add_zone)
            neighbours.append(new_state)
    return neighbours

def random_state():
    return set(random.sample(range(TOTAL_ZONES), DRIVERS))
def test_system():
    for i in range(3):
        state = random_state()
        # Fitness
        f = fitness(state, demands)
        # Neighbours
        neighbours = get_neighbours(state)
        print(f"\nTest Case {i+1}")
        print("State:", state)
        print("Fitness:", f)
        print("Number of neighbours:", len(neighbours))
        valid = all(len(n) == DRIVERS and len(n) == len(set(n)) for n in neighbours)
        print("All neighbours valid (size=10, no duplicates):", valid)

test_system()

#part b
def hc_driver(state, demands, variant="first_choice"):
    current = state
    current_fit = fitness(current, demands)
    steps = 0
    while True:
        steps += 1
        neighbours = get_neighbours(current)
        if variant == "first_choice":
            random.shuffle(neighbours)
            improved = False
            for n in neighbours:
                f = fitness(n, demands)
                if f > current_fit:
                    current = n
                    current_fit = f
                    improved = True
                    break
            if not improved:
                break

        elif variant == "stochastic":
            better = [(n, fitness(n, demands)) for n in neighbours if fitness(n, demands) > current_fit]
            if not better:
                break
            current, current_fit = random.choice(better)
        else:
            raise ValueError("Invalid variant")

    return current, current_fit, steps

def rrhc_driver(num_restarts, demands, variant="first_choice"):
    best_state = None
    best_fitness = float('-inf')
    fitness_per_restart = []
    for _ in range(num_restarts):
        init_state = random_state()
        final_state, final_fit, _ = hc_driver(init_state, demands, variant)
        fitness_per_restart.append(final_fit)
        if final_fit > best_fitness:
            best_fitness = final_fit
            best_state = final_state
    return best_state, best_fitness, fitness_per_restart

def index_to_coord(i):
    return (i // 6, i % 6)

best_state, best_fit, fitness_list = rrhc_driver(
    num_restarts=30,
    demands=demands,
    variant="first_choice"
)

print("Best State:", best_state)
print("Best Fitness:", best_fit)
print("\nDriver Positions (row, col):")
for idx in sorted(best_state):
    print(index_to_coord(idx))

print("\nBest Fitness per Restart:")
print(fitness_list)

#part c
import random
def ga_fitness(chromosome, demands):
    return sum(demands[i] for i in chromosome) - (5 * 10)

def ordered_crossover(p1, p2):
    size = len(p1)
    start, end = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[start:end+1] = p1[start:end+1]
    p2_items = [x for x in p2 if x not in child]

    j = 0
    for i in range(size):
        if child[i] is None:
            child[i] = p2_items[j]
            j += 1
    return sorted(child)

def ga_mutate(chromosome, p_m):
    if random.random() < p_m:
        new_chrom = chromosome.copy()
        remove_idx = random.randint(0, len(new_chrom) - 1)
        unused = list(set(range(TOTAL_ZONES)) - set(new_chrom))
        new_val = random.choice(unused)
        new_chrom[remove_idx] = new_val
        return sorted(new_chrom)
    return chromosome

def tournament_selection(population, demands, k=3):
    selected = random.sample(population, k)
    return max(selected, key=lambda x: ga_fitness(x, demands))

def run_driver_ga(pop_size, generations, p_m):
    population = [sorted(random.sample(range(TOTAL_ZONES), 10)) for _ in range(pop_size)]

    best_solution = None
    best_fitness = float('-inf')

    for _ in range(generations):
        new_population = []
        for _ in range(pop_size):
            p1 = tournament_selection(population, demands)
            p2 = tournament_selection(population, demands)
            child = ordered_crossover(p1, p2)
            child = ga_mutate(child, p_m)
            new_population.append(child)
        population = new_population
        for chrom in population:
            f = ga_fitness(chrom, demands)
            if f > best_fitness:
                best_fitness = f
                best_solution = chrom

    return best_solution, best_fitness

best_sol, best_fit = run_driver_ga(pop_size=30,generations=100,p_m=0.1)
print("Best Chromosome:", best_sol)
print("Best Fitness:", best_fit)
print("\nDriver Positions (row, col):")
for idx in best_sol:
    print(index_to_coord(idx))   

#part d
import statistics
TRIALS = 20
rrhc_results = []
ga_results = []
for _ in range(TRIALS):
    _, rrhc_best, _ = rrhc_driver(num_restarts=30,demands=demands,variant="first_choice")
    rrhc_results.append(rrhc_best)
    _, ga_best = run_driver_ga(pop_size=30,generations=100,p_m=0.1)
    ga_results.append(ga_best)

def compute_stats(results):
    mean_val = statistics.mean(results)
    std_val = statistics.stdev(results)
    best_val = max(results)
    return mean_val, std_val, best_val

rrhc_mean, rrhc_std, rrhc_best = compute_stats(rrhc_results)
ga_mean, ga_std, ga_best = compute_stats(ga_results)
print("\n=== Comparison Table ===")
print("Algorithm | Mean Fitness | Std Dev | Best Run")
print("---------------------------------------------")
print(f"RRHC      | {rrhc_mean:.2f}       | {rrhc_std:.2f}   | {rrhc_best}")
print(f"GA        | {ga_mean:.2f}       | {ga_std:.2f}   | {ga_best}")