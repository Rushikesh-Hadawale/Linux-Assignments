"""Calculate a sample average."""

def average(values):
    if not values:
        raise ValueError("supply at least one value")
    return sum(values) / len(values)
