
import pandas as pd

# Read the original application data
data = pd.read_csv("input/practice-data.csv")

# Validation 1: Check total records
if len(data) == 24:
    print("Test 1: PASS - 24 records found")
else:
    print("Test 1: FAIL - Incorrect record count")

# Validation 2: Check for missing values
if data.isnull().sum().sum() == 0:
    print("Test 2: PASS - No missing values")
else:
    print("Test 2: FAIL - Missing values found")

# Validation 3: Check valid application statuses
valid_statuses = ["pending", "open", "closed"]

if data["status"].isin(valid_statuses).all():
    print("Test 3: PASS - All statuses are valid")
else:
    print("Test 3: FAIL - Invalid status found")

# Validation 4: Check date format
dates = pd.to_datetime(data["submitted_date"], errors="coerce")

if dates.notnull().all():
    print("Test 4: PASS - All dates are valid")
else:
    print("Test 4: FAIL - Invalid date format found")
