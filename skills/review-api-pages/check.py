"""API design example with made-up data."""
rows = [(10, 1), (10, 2), (11, 3)]
assert [i for t, i in rows if t > 10] == [3]
cursor = rows[0]
seen = [cursor[1]]
while True:
    page = [r for r in rows if r > cursor][:1]
    if not page:
        break
    cursor = page[-1]
    seen.append(cursor[1])
assert seen == [1, 2, 3]
print("PASS review-api-pages")
