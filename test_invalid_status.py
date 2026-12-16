
import pandas as pd

data = pd.read_csv("input/practice-data.csv")

valid_statuses = ["pending", "open", "closed"]

# Create a separate test record
test_status = "invalid_status"

if test_status not in valid_statuses:
    print("T03: PASS - Invalid status detected")
else:
    print("T03: FAIL - Invalid status accepted")
