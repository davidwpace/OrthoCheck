def correct(xs):
    mean = sum(xs) / len(xs)
    return sum((x - mean)**2 for x in xs) / len(xs)


def sample(xs):
    return correct(xs) * len(xs) / (len(xs) - 1) if len(xs) > 1 else 0


def sign(xs):
    return -correct(xs)


def cancellation(xs):
    return sum(x*x for x in xs) / len(xs) - (sum(xs) / len(xs))**2


def offset(xs):
    return correct(xs) + 1



def mirrored_test(xs):
    # Repeats the same mistaken sample convention.
    mean = sum(xs) / len(xs)
    return sum((x - mean)**2 for x in xs) / (len(xs) - 1)
