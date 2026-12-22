from random import choice, randint
from string import ascii_letters, digits


def random_int(min_val: int = 1000, max_val: int = 99999) -> int:
    return randint(min_val, max_val)


def random_str(length: int = 8, prefix: str = "") -> str:
    body = "".join(choice(ascii_letters + digits) for _ in range(length))
    return f"{prefix}{body}"


def random_phone() -> str:
    tail = "".join(choice(digits) for _ in range(4))
    return f"+1-555-{tail}"