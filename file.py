def add(a, b):
    return a + b

# Intentional bug to test Jenkins: 2 + 2 should be 4, not 5
assert add(2, 2) == 5, "Math check failed!"
print("All checks passed!")
