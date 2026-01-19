from sort_packages import sort

def run_tests():
    # STANDARD
    assert sort(50, 50, 50, 10) == "STANDARD"

    # SPECIAL (bulky by volume)
    assert sort(100, 100, 100, 10) == "SPECIAL"

    # SPECIAL (bulky by dimension)
    assert sort(150, 10, 10, 5) == "SPECIAL"

    # SPECIAL (heavy only)
    assert sort(50, 50, 50, 20) == "SPECIAL"

    # REJECTED (bulky + heavy)
    assert sort(200, 50, 50, 25) == "REJECTED"

    # Edge cases
    assert sort(100, 100, 100, 20) == "REJECTED"
    assert sort(149, 149, 45, 19) == "STANDARD"

    print("All tests passed!")


if __name__ == "__main__":
    run_tests()
