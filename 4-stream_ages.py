#!/usr/bin/python3
import seed


def stream_user_ages():
    """
    Generator yielding user ages one by one
    """
    connection = seed.connect_to_prodev()
    cursor = connection.cursor()
    cursor.execute("SELECT age FROM user_data")

    for (age,) in cursor:
        yield age

    cursor.close()
    connection.close()


def calculate_average_age():
    total = 0
    count = 0

    for age in stream_user_ages():
        total += age
        count += 1

    return total / count if count else 0


if __name__ == "__main__":
    avg = calculate_average_age()
    print(f"Average age of users: {avg}")
