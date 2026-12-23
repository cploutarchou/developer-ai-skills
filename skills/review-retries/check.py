"""Code review example with made-up data."""
ledger = {}
def ingest(key, cents):
    if key in ledger:
        return "duplicate" if ledger[key] == cents else "review"
    ledger[key] = cents
    return "saved"

assert [ingest("T7", x) for x in (8000, 8000, 8100)] == ["saved", "duplicate", "review"]
assert ledger == {"T7": 8000}
print("PASS review-retries")
