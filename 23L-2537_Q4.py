#part a
import random
def f(x):
    return -x**2 + 14*x + 5
# 1. Decode: binary list -> integer
def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)

# 2. Fitness Function
def fitness(chromosome):
    x = decode(chromosome)
    return f(x)

# 3. Roulette Wheel Selection
def roulette_select(population):
    fitness_values = [fitness(ind) for ind in population]
    total_fitness = sum(fitness_values)
    if total_fitness == 0:
        return random.choice(population)
    r = random.random()
    cumulative = 0
    for ind, fit in zip(population, fitness_values):
        cumulative += fit / total_fitness
        if r <= cumulative:
            return ind

# 4. crossover
def single_point_crossover(parent1, parent2, point):
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

# 5. Mutation 
def mutate(chromosome, p_m):
    mutated = []
    for bit in chromosome:
        if random.random() < p_m:
            mutated.append(1 - bit)  
        else:
            mutated.append(bit)
    return mutated

test_chromosomes = [[0,1,1,0], [1,0,0,1], [1,1,0,0], [0,0,1,1]]

print("Testing decode and fitness:\n")
for chrom in test_chromosomes:
    x = decode(chrom)
    fit = fitness(chrom)
    print(f"{chrom} -> x = {x}, f(x) = {fit}")

#part b
import random
def f(x):
    return -x**2 + 14*x + 5
# 1. Decode: binary list -> integer
def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)

# 2. Fitness Function
def fitness(chromosome):
    x = decode(chromosome)
    return f(x)

# 3. Roulette Wheel Selection
def roulette_select(population):
    fitness_values = [fitness(ind) for ind in population]
    total_fitness = sum(fitness_values)
    if total_fitness == 0:
        return random.choice(population)
    r = random.random()
    cumulative = 0
    for ind, fit in zip(population, fitness_values):
        cumulative += fit / total_fitness
        if r <= cumulative:
            return ind

# 4. crossover
def single_point_crossover(parent1, parent2, point):
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

# 5. Mutation 
def mutate(chromosome, p_m):
    mutated = []
    for bit in chromosome:
        if random.random() < p_m:
            mutated.append(1 - bit)  
        else:
            mutated.append(bit)
    return mutated

test_chromosomes = [[0,1,1,0], [1,0,0,1], [1,1,0,0], [0,0,1,1]]

print("Testing decode and fitness:\n")
for chrom in test_chromosomes:
    x = decode(chrom)
    fit = fitness(chrom)
    print(f"{chrom} -> x = {x}, f(x) = {fit}")

#part c
import random
import statistics
def run_ga_experiment(pop_size, num_generations, p_m, elitism):
    population = [[random.randint(0,1) for _ in range(4)] for _ in range(pop_size)]
    best_overall = float('-inf')
    found_optimal = False
    gen_to_50 = None
    for gen in range(num_generations):
        fitness_vals = [fitness(ind) for ind in population]
        decoded = [decode(ind) for ind in population]
        best_fit = max(fitness_vals)
        best_x = decoded[fitness_vals.index(best_fit)]
        # Track best overall
        if best_fit > best_overall:
            best_overall = best_fit

        # Check if optimal found
        if best_x == 7:
            found_optimal = True

        # Track generation where f >= 50
        if gen_to_50 is None and best_fit >= 50:
            gen_to_50 = gen
        new_population = []

        if elitism:
            best_ind = population[fitness_vals.index(best_fit)]
            new_population.append(best_ind)

        while len(new_population) < pop_size:
            p1 = roulette_select(population)
            p2 = roulette_select(population)

            point = random.randint(1,3)
            c1, c2 = single_point_crossover(p1, p2, point)

            c1 = mutate(c1, p_m)
            c2 = mutate(c2, p_m)

            new_population.append(c1)
            if len(new_population) < pop_size:
                new_population.append(c2)

        population = new_population

    return best_overall, found_optimal, gen_to_50

def experiment_elitism():
    trials = 30
    for elitism in [False, True]:
        best_fitness_list = []
        found_optimal_count = 0
        gens_to_50_list = []

        for _ in range(trials):
            best_fit, found_opt, gen50 = run_ga_experiment(
                pop_size=4,
                num_generations=20,
                p_m=0.1,
                elitism=elitism
            )

            best_fitness_list.append(best_fit)
            if found_opt:
                found_optimal_count += 1

            if gen50 is not None:
                gens_to_50_list.append(gen50)

        print(f"\nElitism = {elitism}")
        print("Average Best Fitness:", sum(best_fitness_list)/trials)
        print("Runs reaching x=7:", found_optimal_count)
        print("Avg generations to f>=50:",
              sum(gens_to_50_list)/len(gens_to_50_list) if gens_to_50_list else "N/A")

def experiment_mutation_rates():
    trials = 30
    p_values = [0.01, 0.1, 0.3, 0.5]

    print("\nMutation Rate vs Avg Best Fitness")
    print("----------------------------------")
    for p_m in p_values:
        best_fitness_list = []
        for _ in range(trials):
            best_fit, _, _ = run_ga_experiment(
                pop_size=4,
                num_generations=20,
                p_m=p_m,
                elitism=False
            )
            best_fitness_list.append(best_fit)

        avg_fit = sum(best_fitness_list)/trials
        print(f"p_m = {p_m} -> Avg Best Fitness = {avg_fit}")

experiment_elitism()
experiment_mutation_rates()

#part d - see report