"""Documentation example with made-up data."""
def report(values):
    if len(values) != 3 or None in values:
        return "incomplete", None
    return "complete", sum(values)

assert report([0, 0, None]) == ("incomplete", None)
assert report([0, 0]) == ("incomplete", None)
assert report([0, 0, 0]) == ("complete", 0)
assert report([1, 2, 3]) == ("complete", 6)
print("PASS document-results")
