# ! move zero at the end
# def move_all_zero(arr):
#     j = 0
#     for i in range(len(arr)):
#         if arr[i] != 0:
#             arr[i], arr[j] = arr[j], arr[i]
#             j += 1
#     return arr

# arr=list(map(int,input().split()))
# x = move_all_zero(arr)
# print(*x)


#! find secondLargest number
# def second_largest(n, arr):
#     firstMax = float("-inf")
#     secondMax = float("-inf")
#     for i in arr:
#         if i > firstMax:
#             secondMax = firstMax
#             firstMax = i
#         elif i != firstMax and i > secondMax:
#             secondMax = i
#     return secondMax


# n = int(input())
# arr = list(map(int, input().split()))
# x = second_largest(n, arr)
# print(x)


#! non repeating number
# def non_repeating(n, arr):
#     obj = {}
#     for i in arr:
#         if i in obj:
#             obj[i] += 1
#         else:
#             obj[i] = 1

#     for j in obj:
#         if obj[j] == 1:
#             return j


# n = int(input())
# arr = list(map(int, input().split()))
# x = non_repeating(n, arr)
# print(x)


#! anagram
# def anagram(s1, s2):
#     if len(s1) != len(s2):
#         return "Not Anagram"
#     obj = {}
#     for i in s1:
#         if i in obj:
#             obj[i] += 1
#         else:
#             obj[i] = 1

#     for i in s2:
#         if i not in obj or obj[i] == 0:
#             return "Not Anagram"
#         obj[i] -= 1
#     return "Anagram"


# s1 = input().strip()
# s2 = input().strip()
# print(anagram(s1, s2))

#! Rotate matrix 90°
# ~ map convert each string into integer
# def rotate(n, matrix):
#     for i in range(n):
#         for j in range(i, n):
#             matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

#     for i in matrix:
#         i.reverse()
#     return matrix


# n = int(input())
# matrix = []
# for i in range(n):
#     row = list(map(int, input().split()))
#     matrix.append(row)

# x = rotate(n, matrix)
# for i in x:
#     print(*i)


#! Matrix Boundary Traversal

# n = int(input())
# matrix = []
# for i in range(n):
#     rows = list(map(int, input().split()))
#     matrix.append(rows)

# for j in range(0, n):
#     print(matrix[0][j], end=" ")

# for i in range(1, n):
#     print(matrix[i][n - 1], end=" ")

# for j in range(n - 2, -1, -1):
#     print(matrix[n - 1][j], end=" ")

# for i in range(n - 2, 0, -1):
#     print(matrix[i][0], end=" ")


#! spiral matrix traversal
# n = int(input())
# matrix = []
# for i in range(n):
#     rows = list(map(int, input().split()))
#     matrix.append(rows)

# top = 0
# right = n - 1
# bottom = n - 1
# left = 0

# while top <= bottom and left <= right:
#     for j in range(left, right + 1):
#         print(matrix[top][j], end=" ")
#     top += 1
#     for i in range(top, bottom + 1):
#         print(matrix[i][right], end=" ")
#     right -= 1
#     if top <= bottom:
#         for j in range(right, left - 1, -1):
#             print(matrix[bottom][j], end=" ")
#         bottom -= 1
#     if left <= right:
#         for i in range(bottom, top - 1, -1):
#             print(matrix[i][left], end=" ")
#         left += 1


#! sum of the diagonals
# n = int(input())
# matrix = []
# for i in range(n):
#     rows = list(map(int, input().split()))
#     matrix.append(rows)

# sum = 0
# for i in range(n):
#     for j in range(n):
#         if i == j:
#             sum += matrix[i][j]
#         if j == n - i - 1 and i != j:
#             sum += matrix[i][j]

# print(sum)

# ! Pair of given sum
# def pairTwoSum(k, arr):
#     obj = {}    
#     count = 0
#     for i in arr:
#         value = k - i
#         if value in obj:
#             count += 1
#         obj[i] = 1
#     return count

# k = int(input())
# arr = list(map(int, input().split()))
# print(pairTwoSum(k, arr))

# def validString(s):
#     if s.isupper():
#         return True
#     if s.islower():
#         return True
#     if s[0].isupper() and s[1::].islower():
#         return True
#     return False

# s = input()
# print(validString(s))


# def minDeletionSize(strs):
#     count = 0
#     n = len(strs)
#     m = len(strs[0])

#     for col in range(m):
#         for row in range(1, n):
#             if strs[row][col] < strs[row - 1][col]:
#                 count += 1
#                 break 

#     return count



# strs = input().split()
# print(minDeletionSize(strs))

# def countSubstrings(s):
#     count = 0
#     current = 0

#     for ch in s:
#         if ch == '1':
#             current += 1
#             count += current
#         else:
#             current = 0

#     return count

# s = input()
# print(countSubstrings(s))


import math

def bulbSwitch(n):
    return int(math.sqrt(n))


# Input
n = int(input())
print(bulbSwitch(n))