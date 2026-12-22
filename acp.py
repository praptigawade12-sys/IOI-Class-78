def steppingNumbers(n, m):
    result = []

    if n == 0:
        result.append(0)

    q = list(range(1, 10))

    while q:
        num = q.pop(0)

        if num > m:
            continue

        if num >= n:
            result.append(num)

        last = num % 10

        if last > 0:
            q.append(num * 10 + last - 1)

        if last < 9:
            q.append(num * 10 + last + 1)

    return sorted(result)


n = int(input("Enter n: "))
m = int(input("Enter m: "))

print("Stepping Numbers:", steppingNumbers(n, m))
