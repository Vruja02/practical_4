odd_numbers = []

for num in range(1, 101):
    if num % 2 != 0:
        odd_numbers.append(num)

print("List of odd numbers between 1 to 100:")
print(odd_numbers)

print("\nMinimum odd number:", min(odd_numbers))
print("Maximum odd number:", max(odd_numbers))
print("Total sum of odd numbers:", sum(odd_numbers))


# Odd Numbers Between 1 to 50

odd_numbers = [i for i in range(1, 51) if i % 2 != 0]

print("List of odd numbers:", odd_numbers)

# Total of first three minimum odd numbers
min_three_total = sum(odd_numbers[:3])
print("Total of three minimum odd numbers:", min_three_total)

# Total of last three maximum odd numbers
max_three_total = sum(odd_numbers[-3:])
print("Total of three maximum odd numbers:", max_three_total)

# Average of odd numbers
average = sum(odd_numbers) / len(odd_numbers)
print("Average of odd numbers:", average)

