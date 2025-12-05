
N = int(input("N = "))

strings = []
for _ in range(N):
    s = input("Enter:")
    strings.append(s)

print(strings)


total_length = sum(len(s) for s in strings)
average_length = total_length / N

print(average_length)