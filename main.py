# import sys
# a = []
# i = -1
# while sys.getrefcount(i) > 3:     
#     a.append(i)
#     i -= 1
# a.reverse()
# i = 0
# while sys.getrefcount(i) > 3:    
#     a.append(i)
#     i += 1

# print(a)


import sys

a = [i for i in range(-10, 1030) if sys.getrefcount(i) > 3]

print(a)