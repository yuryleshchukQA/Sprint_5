import random
import string


def generate_email():
    name = ''.join(random.choices(string.ascii_lowercase, k=8))
    return f"{name}@test.com"