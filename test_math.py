#!/usr/bin/env python3
import math_tools

# Test normal cases
assert math_tools.factorial(0) == 1
assert math_tools.factorial(1) == 1
assert math_tools.factorial(5) == 120
assert math_tools.factorial(10) == 3628800

# Test error handling for negative numbers
try:
    math_tools.factorial(-1)
    assert False, "Should have raised ValueError"
except ValueError as e:
    assert "negative" in str(e).lower()

print("All tests passed!")
