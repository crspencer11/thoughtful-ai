def sort_packages(width, height, length, mass: int) -> str:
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

