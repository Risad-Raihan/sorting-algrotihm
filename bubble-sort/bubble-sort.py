arr = [5,1,4,2,8]
n = len(arr)

for i in range(n):
    print(f"outer lopp i =", i)
    for j in range(0, n - i - 1):
        print(f"     inner loop j = ",j)