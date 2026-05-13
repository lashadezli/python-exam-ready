def validator(func):
    def wrapper(r,h):
        if r<0 or h<0:
            r=abs(r) # It returns the absolute value of a number. abs(-5) ->5
            h=abs(h) # It returns the absolute value of a number.
        return func(r,h)
    return wrapper

@validator
def volume(r,h):
    import numpy as np
    return np.pi * r**2 * h

print(volume(r=-2, h=-1))


########### Built-in decorator: @lru_cache
from functools import lru_cache
@lru_cache  # remembers results so it doesn't recalculate
def fib(n):
    if n==0 or n==1:
        return 1
    return fib(n-1)+fib(n-2)

#### Recursion — function calling itself
#### A recursive function solves a big problem by breaking it
##### into a smaller version of itself.

def countdown(n):
    if n==0 :    # BASE CASE — stop here
        print("Done!")
        return
    print(n)
    countdown(n-1)   # calls ITSELF with smaller n

countdown(5)


import time
from functools import lru_cache

@lru_cache  # BASE CASE — must always exist!
def fib(n):
    if n==0 or n==1:
        return 1
    return fib(n-1)+fib(n-2)

start = time.time()
print(fib(50))
print(f"{time.time()-start} seconds")