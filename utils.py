def calculate_average(numbers):
    """Return the average of a list of numbers, or 0 if the list is empty."""
    if not numbers:
        return 0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    """Return the uppercased name from a user dict, or None if missing or empty."""
    if not user:
        return None
    return user.get("name", "").upper() or None