def is_perfect_number_optimized(n):
    """
    判断一个数是否为完全数（优化版）
    优化点：只需遍历 1 到 sqrt(n) 的范围，减少不必要的计算
    """
    if n < 2:
        return False
    sum_of_divisors = 1  # 因数 1 一定是任何数的因数
# 遍历 2 到 sqrt(n)，同时加上配对的因数 n // i
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            sum_of_divisors += i
            if i != n // i:  # 防止平方数重复添加因数
               sum_of_divisors += n // i
# 判断真因数和是否等于 n
    return sum_of_divisors == n
def find_perfect_numbers_optimized(limit):
    """
    找到指定范围内的所有完全数（优化版）
    """
    print(f"范围 1 到 {limit} 内的完全数有：")
# 遍历 1 到 limit 范围内的每个数
    for num in range(1, limit + 1):
        if is_perfect_number_optimized(num):
            print(num)
def is_prime(n):
    """
    判断一个数是否为素数
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True
def find_mersenne_prime(limit):
    """
    找到所有小于或等于 limit 的梅森素数，并生成相应的完全数
    """
    print(f"寻找梅森素数和生成的完全数（p <= {limit}）：")
    # 遍历从 2 到 limit 范围内的所有素数 p
    for p in range(2, limit + 1):
        if is_prime(p):  # 检查 p 是否为素数
            mersenne_number = 2**p - 1  # 计算梅森数 2^p - 1
            if is_prime(mersenne_number):  # 检查梅森数是否为素数
                perfect_number = 2**(p - 1) * mersenne_number  # 生成完全数
    print(f"p = {p}, 梅森素数 = {mersenne_number}, 完全数 = {perfect_number}")
# 示例调用：找出 p <= 31 的梅森素数及其对应的完全数
find_mersenne_prime(31)
# 示例调用：寻找 1 到 10000 范围内的完全数
find_perfect_numbers_optimized(10000)