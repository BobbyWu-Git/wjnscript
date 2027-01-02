"""Public stand-in. The private version also watched the subscription meter before every request.

Everything that counts, checks or replays works with this file. New model calls are refused.
"""


def available():
    """Free memory. The recounts here are small, so they never have to wait."""
    return float("inf")


def wait_room():
    pass


def guard(tag):
    raise RuntimeError("No model calls in the public copy: " + str(tag))


def batch(fn, items, n=5):
    for item in items:
        fn(*item)
