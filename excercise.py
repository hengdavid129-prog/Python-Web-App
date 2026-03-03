# Tuples

def find_minimum_value(numbers):
    for i in range(0, len(numbers) - 1):
        if numbers[i] < numbers[i+1]:
            minimum_value = numbers[i]

    return minimum_value

def find_maximum_value(numbers):
    for i in range(0, len(numbers) - 1):
        if numbers[i] > numbers[i+1]:
            maximum_value = numbers[i]
    return maximum_value


def analyze_numbers(numbers):
    # min_number = min(numbers)

    # max_number = max(numbers)
    min_number = find_minimum_value(numbers)

    max_number = find_maximum_value(numbers)
    
    # max_number = 0
    # for num in numbers:
    #     if num > max_number:
    #         max_number = num

    # min_number = max_number
    # for num in numbers:
    #     if num < min_number:
    #         min_number = num
            

    average_number = sum(numbers) / len(numbers)

    return min_number, max_number, average_number

print(analyze_numbers([5, 2, 9, 1, 7]))

