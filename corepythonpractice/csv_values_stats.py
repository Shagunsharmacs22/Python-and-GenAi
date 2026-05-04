csv_values = "23,45,67,12"
numbers = [int(value) for value in csv_values.split(",")]
mean_value = sum(numbers) / len(numbers)
max_value = max(numbers)

print(f"Values: {numbers}")
print(f"Mean: {mean_value:.2f}")
print(f"Maximum: {max_value}")
