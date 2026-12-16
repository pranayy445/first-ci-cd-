def greet(name: str) -> str:
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("Name cannot be empty")
    return f"Hello, {cleaned}! Pipeline is live."


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    print(greet("Jenkins"))
