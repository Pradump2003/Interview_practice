#! GCD by Euclidean Algorithm
# def gcd(a, b):
#     if b == 0:
#         return a
#     return gcd(b, a % b)

# print(gcd(15,50))


#! LCM
# * product of numbers = GCD*LCM
# def GCD(a, b):
#     if b == 0:
#         return a
#     return GCD(b, a % b)


# def LCM(a, b):
#     return a * b // GCD(a, b)


# print(LCM(15, 45))

#! Important maximum Sub Array using kadanes's algorithm


def maximum_subarray(arr):
    curSum = 0
    maxSum = arr[0]
    for i in range(len(arr)):
        curSum += arr[i]
        if curSum > maxSum:
            maxSum = curSum
        if curSum < 0:
            curSum = 0
    return maxSum


arr = list(map(int, input().split()))
print(maximum_subarray(arr))
