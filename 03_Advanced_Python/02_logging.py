
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# TASK 2: Calculate average and warn about low scores
def calculate_average(numbers):
    logging.info("Starting average calculation")

    if not numbers:
        logging.error("Cannot calculate average of an empty list")
        raise ValueError("Numbers cannot be empty")

    for score in numbers:
        if score < 35:
            logging.warning("Low score detected: %d", score)

    logging.debug("Received numbers: %s", numbers)

    average = sum(numbers) / len(numbers)

    logging.info("Average calculated: %.2f", average)
    return average


# Find user
def find_user(users, username):
    logging.info("Searching for user: %s", username)

    if username in users:
        logging.info("User found: %s", username)
        return users[username]

    logging.warning("User not found: %s", username)
    return None


# TASK 4: Check password length
def check_password(password):
    logging.info("Checking password length")

    if len(password) < 8:
        logging.warning("Password is too short")
        return False

    logging.info("Password length is valid")
    return True


if __name__ == "__main__":

    scores = [80, 90, 25, 95]

    print("Average:", calculate_average(scores))

    users = {
        "Asha": "asha@example.com",
        "Ravi": "ravi@example.com"
    }

    print("Email:", find_user(users, "Asha"))
    print("Missing user:", find_user(users, "Neha"))

    print("Password:", check_password("hello123"))
    print("Password:", check_password("abc"))
