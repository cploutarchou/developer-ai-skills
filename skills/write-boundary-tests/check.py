"""Test generation example with made-up data."""
events = [0, 86399, 86400, 172799, 172800]
def report(start, end):
    return [t for t in events if start <= t < end]

assert report(0, 86400) == [0, 86399]
assert report(86400, 172800) == [86400, 172799]
assert sum(a <= 86400 <= b for a,b in [(0,86400),(86400,172800)]) == 2
print("PASS write-boundary-tests")
