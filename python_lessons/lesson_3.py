# Fibonacci series
# the sum of two elements defines the next
a, b = 0, 1
while a < 10:
    print(a)
    a, b = b, a + b

# Experessions on the R.H.S are evaluated first before any of the assignments take place
# The while lool executes as long as the condition (here: a < 10) remains true.

a, b = 0, 1
while a < 1000:
    print(a)
    a, b = b, a + b