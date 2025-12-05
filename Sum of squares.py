
N = int(input("N = "))

numbers = []
for _ in range(N):
    num = int(input("Enter:"))
    numbers.append(num)

print(numbers)


sum_of_squares = sum(x*x for x in numbers)

print(sum_of_squares)