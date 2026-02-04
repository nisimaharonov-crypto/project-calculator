def find_max_and_min(numbers):
    """
    Find the maximum and minimum values in a list.

    Args:
        numbers: list of integers

    Returns:
        tuple of (max_value, min_value)
    """
    max_value = 0
    min_value = 0

    for num in numbers:
        if num > max_value:
            max_value = num
        if num < min_value:
            min_value = num

    return max_value, min_value


def get_numbers_from_user():
    """
    Get numbers from user input.

    Returns:
        List of integers
    """
    numbers = []

    print("Enter numbers (enter 'q' to finish):")

    while True:
        user_input = input("Enter number: ")

        if user_input == "q":
            break

        numbers.append(int(user_input))

    return numbers


def main():
    numbers = get_numbers_from_user()
    maximum, minimum = find_max_and_min(numbers)
    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")


if __name__ == "__main__":
    main()