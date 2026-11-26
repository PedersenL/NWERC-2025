import sys
input = sys.stdin.readline
lis = [500,200,100,50,20,10,5,2,1]
def solve():
    line = input()
    if not line:
        return
    n = int(line)
    for idx in range(2):
        rem, dp, coinset = n,1,[]
        for coin in lis[idx:]:
            while rem >= coin:
                rem -= coin
                coinset.append(str(coin))
                dp |= (dp << coin)
        if n % 2 != 0 or (dp & (1 << n//2))==0:
            print(len(coinset))
            print(' '.join(coinset))
            return
    print('splittable')
if __name__ == '__main__':
    solve()
# def calc(num):
#     ret = []
#     for i in lis:
#         while num >= i:
#             num -= i
#             ret.append(str(i))
#     return ret
# n = int(input()) #max 10k
# digits = [n//(10**i)%10 for i in range(5)] #1, 10, 100 ...
# good = True
# # print(digits)
# for digit in digits[:3]:
#     if digit != 4 and digit !=0:
#         good = False
# totlis = []
# if good and digits[3] % 2 == 1:
#     good = False
#     totlis += [str(200)]*digits[3]*5
#     n -= 1000*digits[3]
# if good:
#     print('splittable')
# else:
#     totlis += calc(n)
#     print(len(totlis))
#     print(' '.join(totlis))
    