def sort(width, height, length, mass: int) -> str:
    # non-neg inputs
    if min(width, height, length, mass) < 0:
        raise ValueError("Inputs must be non-negative")

    # determine if the package is bulky
    volume = width * height * length
    bulky = volume >= 1_000_000 or max(width, height, length) >= 150

    # determine if the package is heavy
    heavy = mass >= 20

    # dispatch logic using ternary operator
    return (
        "REJECTED" if bulky and heavy
        else "SPECIAL" if bulky or heavy
        else "STANDARD"
    )

