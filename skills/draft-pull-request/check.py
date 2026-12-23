"""Pull request preparation example with made-up data."""
trades = list(range(50))
names = {i: "Sample" for i in range(34)}
wrong = [(i, names[i]) for i in trades if i in names]
fixed = [(i, names.get(i, "")) for i in trades]
assert len(wrong) == 34
assert [i for i, _ in fixed] == trades
assert sum(name == "" for _, name in fixed) == 16
print("PASS draft-pull-request")
