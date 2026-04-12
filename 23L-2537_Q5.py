#Q5
#part a
import random
def random_chromosome():
    return [(random.randint(0,2), random.randint(0,3)) for _ in range(6)]

def count_conflicts(chromosome):
    conflicts = 0
    for i in range(len(chromosome)):
        for j in range(i+1, len(chromosome)):
            if chromosome[i] == chromosome[j]:
                conflicts += 1
    return conflicts

def fitness(chromosome):
    conflicts = count_conflicts(chromosome)
    return 100 - (10 * conflicts)
print("Chromosome\t\t\t\t\t\tConflicts\tFitness")

for _ in range(5):
    chrom = random_chromosome()
    conf = count_conflicts(chrom)
    fit = fitness(chrom)
    print(f"{chrom}\t{conf}\t\t{fit}")

#part b
def crossover(p1, p2, point):
    c1 = p1[:point] + p2[point:]
    c2 = p2[:point] + p1[point:]
    return c1, c2

def repair(chromosome):
    repaired = chromosome[:]
    for i in range(len(repaired)):
        for j in range(i+1, len(repaired)):
            if repaired[i] == repaired[j]:
                assigned = False
                for _ in range(10):  
                    new_gene = (random.randint(0,2), random.randint(0,3))
                    if new_gene not in repaired:
                        repaired[j] = new_gene
                        assigned = True
                        break
                if not assigned:
                    repaired[j] = (random.randint(0,2), random.randint(0,3))
    return repaired

def mutate(chromosome, p_m):
    mutated = []
    for gene in chromosome:
        if random.random() < p_m:
            mutated.append((random.randint(0,2), random.randint(0,3)))
        else:
            mutated.append(gene)
    return mutated

p1 = [(0,0), (1,1), (2,2), (0,1), (1,2), (2,3)]
p2 = [(0,0), (1,1), (2,2), (0,1), (1,2), (2,3)]  
c1, c2 = crossover(p1, p2, 3)
print("Parent 1:", p1)
print("Parent 2:", p2)
print("Child 1:", c1)
print("Child 2:", c2)
print("Conflicts in Child 1:", count_conflicts(c1))
conflict_chrom = [(0,0), (0,0), (1,1), (2,2), (1,1), (2,3)]
print("\nBefore Repair:", conflict_chrom)
print("Conflicts:", count_conflicts(conflict_chrom))
repaired = repair(conflict_chrom)
print("After Repair:", repaired)
print("Conflicts:", count_conflicts(repaired))

#part c
def tournament_select(population):
    a, b = random.sample(population, 2)
    return a if fitness(a) > fitness(b) else b

def run_scheduling_ga(pop_size, generations, p_m):
    population = [random_chromosome() for _ in range(pop_size)]
    best_per_gen = []
    best_overall = None
    best_conflicts = float('inf')

    for gen in range(generations):
        fitness_vals = [fitness(ind) for ind in population]
        conflicts_vals = [count_conflicts(ind) for ind in population]
        best_idx = fitness_vals.index(max(fitness_vals))
        best_ind = population[best_idx]
        best_fit = fitness_vals[best_idx]
        best_conf = conflicts_vals[best_idx]
        best_per_gen.append(best_fit)

        if best_conf < best_conflicts:
            best_conflicts = best_conf
            best_overall = best_ind
        if best_conf == 0:
            print(f"\nSolution found at generation {gen}: {best_ind}")
        new_population = []

        while len(new_population) < pop_size:
            p1 = tournament_select(population)
            p2 = tournament_select(population)
            point = random.randint(1, 5)
            c1, c2 = crossover(p1, p2, point)
            c1 = repair(c1)
            c2 = repair(c2)
            c1 = mutate(c1, p_m)
            c2 = mutate(c2, p_m)
            new_population.append(c1)
            if len(new_population) < pop_size:
                new_population.append(c2)
        population = new_population

    print("\nBest Schedule Found:", best_overall)
    print("Conflicts:", count_conflicts(best_overall))

    return best_per_gen
run_scheduling_ga(pop_size=20, generations=50, p_m=0.1)

#part d - on report