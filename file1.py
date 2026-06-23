def process_data(a, b, c, d, e, f, g, h, i, j):
    result = 0
    x1 = a + b
    x2 = c + d
    x3 = e + f
    x4 = g + h
    x5 = i + j

    result += x1
    result += x2
    result += x3
    result += x4
    result += x5

    # Long and complex logic
    for i in range(10):
        result += i
        if result % 2 == 0:
            result += 5
        else:
            result -= 3

    for j in range(5):
        result += j * 2

    for k in range(3):
        result -= k

    print("Final Result:", result)