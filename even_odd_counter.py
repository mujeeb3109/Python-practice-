n = int(input("enter a number : "))
even = 0
odd = 0
for i in range(1, n+1):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1
    print(i)
print(f"repeated times of even : {even}")
print(f"repeated times of odd : {odd}")
