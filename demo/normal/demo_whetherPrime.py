import math

def is_prime(num):
    """判断一个数是否为素数"""
    if num < 2:
        return False
    if num == 2:
        return True
    # 减少迭代次数，不考虑偶数
    if num % 2 == 0:
        return False
    # 只需迭代到该数字的平方根即可，但range函数的第二个参数不包括，所以需要加一
    for i in range(3, int(math.sqrt(num)) + 1, 2):
        if num % i == 0:
            return False
    return True
# 判断最大素数，利用range倒序
def is_max_prime(n):
    prime = 2
    for i in range(n,1,-1):
        if is_prime(i):
            prime = i
            break
    return prime
num = int(input())
primes = []
# 减少迭代次数，先存入2后不再考虑偶数，即以3为首项，以2为等差的等差数列循环
if num >= 2:
    primes.append(2)
for i in range(3, num + 1, 2):
    if is_prime(i):
        primes.append(i)
# 输出不大于  N  的 最大素数
print(is_max_prime(num))
print(" ".join(map(str, primes)))
