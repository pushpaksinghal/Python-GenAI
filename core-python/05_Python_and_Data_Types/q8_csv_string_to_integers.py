# Problem 8: Read CSV-like string, convert to integers, compute mean and maximum.

csv_string = "23,45,67,12"
values = list(map(int, csv_string.split(",")))
mean = sum(values) / len(values)
maximum = max(values)
print(f"Mean: {mean}, Maximum: {maximum}")
