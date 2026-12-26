# from function_file import function_name1, function_name2
# import function_file
# function_file.function_name()
import numpy as np
from GOBC_PA import GOBC_PA

# def func(x):  # Rastrigin function
#     y= x[0]**2+x[1]**2-np.cos(18*x[0])-np.cos(18*x[1])
#     return y
# def func(x):
#  return -1*((5/((x[0]+3)**2+1))+(2/((x[0]-4)**2+1))+(3/((x[0]-8)**2+1)))

def func(x):
    y = 4*x[0]**2-2.1*x[0]**4+(1/3)*x[0]**6+x[0]*x[1]-4*x[1]**2+4*x[1]**4
    return y

def func2(x):  # Goldstein-Price's Function
    y = (1 + ((x[0] + x[1] + 1) ** 2) * (
                19 - 14 * x[0] + 3 * x[0] ** 2 - 14 * x[1] + 6 * x[0] * x[1] + 3 * x[1] ** 2)) * (
                    30 + ((2 * x[0] - 3 * x[1]) ** 2) * (
                        18 - 32 * x[0] + 12 * x[0] ** 2 + 48 * x[1] - 36 * x[0] * x[1] + 27 * x[1] ** 2))
    return y

def func3(x):  # 1D Function
    y= x[0]**2-np.cos(18*x[0])
    return y

def func4(x):  # 3D Function
    y= x[0]**2+x[1]**2+x[2]**2-np.cos(18*x[0])-np.cos(18*x[1])-np.cos(18*x[2])
    return y

# min range values for each dimension are in the first row, max range values for each dimension are in the second row
rang = np.array([[-1,-1],[1, 1]])
rang2 = np.array([[-2,-2],[2, 2]])
target=-2
target2=3

rang3 = np.array([[-2],[2]])
rang4 = np.array([[-2,-2,-2],[2, 2, 2]])
target3=-1
target4=-3

N=2
ite=1000
pop_size=60

print('Rastrigin Function:')
Best_point, Best_result, perf, broken_epoch, performance = GOBC_PA(func,rang,target,N,ite,pop_size)
print('-'*40)
print('Goldstein-Prices Function:')
Best_point2, Best_result2, perf2, broken_epoch2, performance2 = GOBC_PA(func2,rang2,target2,N,ite,pop_size)
print('-'*40)
print('1D Function:')
Best_point3, Best_result3, perf3, broken_epoch3, performance3 = GOBC_PA(func3,rang3,target3,1,ite,pop_size)
print('-'*40)
print('3D Function:')
Best_point4, Best_result4, perf4, broken_epoch4, performance4 = GOBC_PA(func4,rang4,target4,3,ite,pop_size)