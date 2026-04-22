num = int(input("Enter a number: "))
temp = num
sum = 0
digits = len(str(num))
while temp > 0:
    dig = temp % 10
    sum = sum + (dig ** digits)
    temp = temp // 10
if sum == num:
    print(num, "is an Armstrong Number")
else:
    print(num, "is NOT an Armstrong Number")