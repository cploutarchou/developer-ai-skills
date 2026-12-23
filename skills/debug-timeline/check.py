"""Debugging example with made-up data."""
from datetime import datetime

slow, release, alert = [datetime.strptime(t, "%H:%M") for t in ("09:50", "10:00", "10:05")]
assert slow < release < alert
assert (release - slow).total_seconds() == 600
assert (alert - release).total_seconds() == 300
print("PASS debug-timeline")
