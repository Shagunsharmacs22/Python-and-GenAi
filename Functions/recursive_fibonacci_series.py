def fibonacci_value(position):
    if position <= 1:
        return position
    return fibonacci_value(position - 1) + fibonacci_value(position - 2)


def generate_fibonacci(n):
    fibonacci_series = []

    for index in range(n):
        fibonacci_series.append(fibonacci_value(index))

    return fibonacci_series


print(generate_fibonacci(6))
