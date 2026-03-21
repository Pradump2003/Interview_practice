#! GCD by Euclidean Algorithm
# def gcd(a, b):
#     if b == 0:
#         return a
#     return gcd(b, a % b)

# print(gcd(15,50))


#! LCM
# * product of numbers = GCD*LCM
def GCD(a, b):
    if b == 0:
        return a
    return GCD(b, a % b)


def LCM(a, b):
    return a * b // GCD(a, b)

print(LCM(15,45))
