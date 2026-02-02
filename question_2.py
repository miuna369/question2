import scipy.stats  as stats
import math

# n=10
# x=3
# p=0.7
# q=0.3

# prob = math.comb(n, x) * (p ** x) * ((1 - p) ** (n - x))
# print(prob)

#================================================================================
# n=5
# p=0.66
# q=0.34
# x=5

# prob=stats.binom.pmf(x,n,p)
# print(f"p(X=4) : {prob : .4f}")
#------------------------------------------
# n=5
# p=0.66
# q=0.34
# x_values=[4,5]
# sum_prob=0
# for x in x_values:
#     prob=stats.binom.pmf(x,n,p)
#     print(f"p(X={x}) : {prob : .4f}")
#     sum_prob+=prob
# print(f"p(x>3) : {sum_prob : .4f}")
#------------------------------------------
# n=5
# p=0.66
# q=0.34
# x=2

# prob=stats.binom.pmf(x,n,p)
# print(f"p(X=2) : {prob : .4f}")
#=================================================================================
# p=0.04
# q=0.96
# x=6
# prob=stats.geom.pmf(x,p)
# print(f"p(X={x}) : {prob : .4f}")
#=================================================================================
# lambda_=1
# x=0
# prob=stats.poisson.pmf(x,mu=lambda_)
# print(prob)
#------------------------------------
lambda_=1
x_values=[1,2,3]
res=0
for x in x_values:
    prob=stats.poisson.pmf(x,mu=lambda_)
    res+=prob
    print(prob)
res=1-res
print(res)
#=================================================================================