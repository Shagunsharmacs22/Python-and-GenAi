from math import factorial
from multiprocessing import Pool


def compute_factorial(number):
    return factorial(number)


def main():
    numbers = [5, 7, 10]

    with Pool() as pool:
        results = pool.map(compute_factorial, numbers)

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
