def sum_n(n):
    s = 0
    for i in range(1, n):
        s += i
    return s
import pdb
pdb.set_trace()
print(sum_n(5))