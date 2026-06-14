# 输入用户需支付的金额和实际支付的金额
remain_pay = float(input())
actualpay = float(input())

# 纸币和硬币的面额
bills = {'50元': 50, '20元': 20, '10元': 10, '5元': 5, '2元': 2, '1元': 1}
coins = {'5角': 0.5, '2角': 0.2, '1角': 0.1, '5分': 0.05, '2分': 0.02, '1分': 0.01}

# 初始化找零字典
change = {**{k: 0 for k in bills}, **{k: 0 for k in coins}}

# 找零金额
money = actualpay - remain_pay

# 输出需支付金额和实际支付金额
print(f'需支付的金额：{remain_pay:.2f}元')
print(f'实际支付的金额：{actualpay:.2f}元')
print(f'找零金额为：{money:.2f}元')

# 使用纸币找零
for bill in bills:
    change[bill], money = divmod(money, bills[bill])
    money = round(money, 2)  # 保留两位小数

# 使用硬币找零
money_in_cents = int(money * 100)  # 转换为分
for coin in coins:
    change[coin], money_in_cents = divmod(money_in_cents, int(coins[coin] * 100))

# 输出找零方案
for bill in bills:
    if change[bill] > 0:
        print(f'{bill}数量为：{int(change[bill])}张')

for coin in coins:
    if change[coin] > 0:
        print(f'{coin}数量为：{int(change[coin])}个')
# ---------------------------------------------------------------------------------
# 根据用户输入，计算找零方案

# 输入用户需支付的金额和实际支付的金额
remain_pay = float(input())
actualpay = float(input())

# 纸币：50元，20元，10元，5元，2元，1元
paper = [50, 20, 10, 5, 2, 1]
# 硬币：5角，2角，1角，5分，2分，1分
coin = [5, 2, 1, 0.5, 0.2, 0.1]

# 初始化纸币和硬币数量列表
papernum = [0] * len(paper)
coinnum = [0] * len(coin)

# 找零金额为
money = actualpay - remain_pay

# 输出需支付金额和实际支付金额
print(f'需支付的金额：{remain_pay:.2f}元')
print(f'实际支付的金额：{actualpay:.2f}元')
print(f'找零金额为：{money:.2f}元')

# 大于或等于1元的一律用纸币
for i in range(len(paper)):
    papernum[i], money = divmod(money, paper[i])

# 小于1元的一律用硬币做找零
money = round(money, 2)  # 确保小数点后两位
decimal = int(money * 100)  # 转换为分

for i in range(len(coin)):
    coinnum[i], decimal = divmod(decimal, int(coin[i] * 10))

# 输出纸币数量
for i in range(len(paper)):
    if papernum[i] > 0:
        print(f'{paper[i]}元纸币数量为：{papernum[i]}张')

# 输出硬币数量（角）
for i in range(3):
    if coinnum[i] > 0:
        print(f'{coin[i]}角硬币数量为：{coinnum[i]}个')

# 输出硬币数量（分）
for i in range(3, len(coin)):
    if coinnum[i] > 0:
        print(f'{int(coin[i] * 10)}分硬币数量为：{coinnum[i]}个')
