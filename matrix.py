from random import *

# matrix = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# def print_matrix(matrix):
#     for row in matrix:
#         for element in row:
#             print(f'{element:2}', end=" ")
#         print()

# matrix = [[randint(1,10) for i in range(3)] for j in range(3)]
# print_matrix(matrix)

n=int(input())
for i in range(n//2+1,0,-1):
    print(' '*((n//2+1)-i),i*'*',' '*((n//2+1)-i))
for i in range(2,n//2+2):
    print(' '*((n//2+1)-i),i*'*',' '*((n//2+1)-i))