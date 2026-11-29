# Academy module 6: Statistics and experiments
# An e-commerce team comparing checkout experiences
from math import sqrt
from statistics import mean, median
def wilson(successes,n,z=1.96):
    if not 0 <= successes <= n or n <= 0: raise ValueError('invalid counts')
    p=successes/n
    center=(p+z*z/(2*n))/(1+z*z/n)
    half=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return center-half,center+half
small,large=wilson(19,20),wilson(1900,2000)
assert large[1]-large[0] < small[1]-small[0]
print('Intervals:',small,large)
print('Outlier example:',mean([4,5,5,6,100]),median([4,5,5,6,100]))
