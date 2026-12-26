import random
import math
import numpy as np

# Best_point, Best_result, perf, broken_epoch, performance = PSO(func, rang, target, N, ite, pop_size)
def PSO(objective_function, rang, target, nv, iterations, particle_size):
    bounds = rang.T
    mm = -1  # if minimization problem, mm = -1; if maximization problem, mm = 1

    w = 0.85  # inertia constant
    c1 = 2  # cognitive constant
    c2 = 2  # social constant

    # ------------------------------------------------------------------------------
    if mm == -1:
        initial_fitness = float("inf")  # for minimization problem
    if mm == 1:
        initial_fitness = -float("inf")  # for maximization problem

    class Particle:
        def __init__(self, bounds):
            self.particle_position = []  # particle position
            self.particle_velocity = []  # particle velocity
            self.local_best_particle_position = []  # best position of the particle
            self.fitness_local_best_particle_position = initial_fitness
            self.fitness_particle_position = initial_fitness

            for i in range(nv):
                self.particle_position.append(
                    random.uniform(bounds[i][0], bounds[i][1]))
                self.particle_velocity.append(random.uniform(-1, 1))

        def evaluate(self, objective_function):
            self.fitness_particle_position = objective_function(np.array(self.particle_position))
            if mm == -1:
                if self.fitness_particle_position < self.fitness_local_best_particle_position:
                    self.local_best_particle_position = list(self.particle_position)
                    self.fitness_local_best_particle_position = self.fitness_particle_position
            if mm == 1:
                if self.fitness_particle_position > self.fitness_local_best_particle_position:
                    self.local_best_particle_position = list(self.particle_position)
                    self.fitness_local_best_particle_position = self.fitness_particle_position

        def update_velocity(self, global_best_particle_position):
            for i in range(nv):
                r1 = random.random()
                r2 = random.random()

                cognitive_velocity = c1 * r1 * (self.local_best_particle_position[i] - self.particle_position[i])
                social_velocity = c2 * r2 * (global_best_particle_position[i] - self.particle_position[i])
                self.particle_velocity[i] = w * self.particle_velocity[i] + cognitive_velocity + social_velocity

        def update_position(self, bounds):
            for i in range(nv):
                self.particle_position[i] = self.particle_position[i] + self.particle_velocity[i]

                if self.particle_position[i] > bounds[i][1]:
                    self.particle_position[i] = bounds[i][1]
                if self.particle_position[i] < bounds[i][0]:
                    self.particle_position[i] = bounds[i][0]

    class PSO_main:
        def __init__(self, objective_function, bounds, particle_size, iterations):
            self.fitness_global_best_particle_position = initial_fitness
            self.global_best_particle_position = []
            self.A = []

            swarm_particle = [Particle(bounds) for _ in range(particle_size)]

            for i in range(iterations):
                for j in range(particle_size):
                    swarm_particle[j].evaluate(objective_function)

                    if mm == -1:
                        if swarm_particle[j].fitness_particle_position < self.fitness_global_best_particle_position:
                            self.global_best_particle_position = list(swarm_particle[j].particle_position)
                            self.fitness_global_best_particle_position = float(swarm_particle[j].fitness_particle_position)
                    if mm == 1:
                        if swarm_particle[j].fitness_particle_position > self.fitness_global_best_particle_position:
                            self.global_best_particle_position = list(swarm_particle[j].particle_position)
                            self.fitness_global_best_particle_position = float(swarm_particle[j].fitness_particle_position)

                for j in range(particle_size):
                    swarm_particle[j].update_velocity(self.global_best_particle_position)
                    swarm_particle[j].update_position(bounds)

                self.A.append(self.fitness_global_best_particle_position)

    # Run PSO
    pso_instance = PSO_main(objective_function, bounds, particle_size, iterations)

    Best_point = pso_instance.global_best_particle_position
    Best_result = pso_instance.fitness_global_best_particle_position
    perf = pso_instance.A
    broken_epoch = iterations
    performance = pso_instance.A

    return np.array([Best_point]), np.array(Best_result), np.array(perf), np.array(broken_epoch), np.array(performance)
