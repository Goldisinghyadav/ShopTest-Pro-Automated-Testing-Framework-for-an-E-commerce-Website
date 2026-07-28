import random
import string

class RandomDataGenerator:
    @staticmethod
    def generate_first_name():
        first_names = ["John", "Jane", "Alice", "Bob", "Charlie", "David", "Emma", "Frank", "Grace", "Henry", "Ivy", "Jack"]
        return random.choice(first_names)

    @staticmethod
    def generate_last_name():
        last_names = ["Smith", "Doe", "Johnson", "Brown", "Taylor", "Miller", "Wilson", "Davis", "Thomas", "White", "Harris"]
        return random.choice(last_names)

    @staticmethod
    def generate_postal_code():
        # Generates a random 5-digit postal code
        return "".join(random.choices(string.digits, k=5))

    @staticmethod
    def generate_random_string(length=8):
        # Generates a random alphanumeric string
        characters = string.ascii_letters + string.digits
        return "".join(random.choices(characters, k=length))
