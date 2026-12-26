import numpy as np
from beecolpy.beecolpy import abc

def sphere(x):
	total = 0
	for i in np.arange(len(x)):
		total += x[i]**2
	return total

# SIX-HUMP CAMEL FUNCTION function has global minimum f (x*) = -1.0316,
# at x*= (0.0898,-0.7126) and (-0.0898, 0.7126).
def six_hump_camel(x):
	return (4*x[0]**2-2.1*x[0]**4+(1/3)*x[0]**6+x[0]*x[1]-4*x[1]**2+4*x[1]**4)

obj_func = six_hump_camel
# obj_func = sphere
range = [(-10,10), (-10,10)]
iteration=100
population_size=60

abc_obj = abc(obj_func,range,colony_size=population_size,iterations=iteration,log_agents=True)
abc_obj.fit() #Execute the algorithm

#If you want to get the obtained solution after execute the fit() method:
solution = abc_obj.get_solution()

#If you want to get the number of iterations executed, number of times that
#scout event occur and number of times that NaN protection actuated:
iterations = abc_obj.get_status()[0]
scout = abc_obj.get_status()[1]
nan_events = abc_obj.get_status()[2]

print('iterations:',iterations)
print('scout:',scout)
print('solution:',solution)
print('Obj func value:',obj_func(solution))
# print(nan_events)

#If you want to get a list with position of all points (food sources) used in each iteration:
food_sources = abc_obj.get_agents()
# print(food_sources)