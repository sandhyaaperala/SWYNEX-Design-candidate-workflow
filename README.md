# Candidate Workflow Design

## 1. Project Overview

This project demonstrates a simple candidate application workflow for a simulated recruitment portal. It defines application statuses, reviewer permissions, data validation rules, and a basic database schema.

## 2. Tools and Technologies

- Python 3
- Pandas library
- CSV files
- SQL
- Visual Studio Code

## 3. Project Structure

- `input/` – Contains the supplied practice data, data dictionary, and validation template.
- `working/` – Contains a working copy of the original practice data.
- `output/` – Contains the workflow definition and SQL schema.
- `evidence/` – Stores screenshots and validation evidence.
- `workflow.py` – Reads the input data and performs initial inspection.
- `validation.py` – Checks record count, missing values, statuses, and date formats.
- `test_missing_input.py` – Tests missing input detection.
- `test_invalid_status.py` – Tests invalid status detection.

## 4. Workflow Design

The application workflow uses three statuses:

- Pending – Application is waiting for review.
- Open – Application remains active.
- Closed – Application is closed.

Proposed permissions:

- Candidate – Can submit an application.
- Recruiter – Can review applications and update their status.
- Viewer – Can view application details but cannot update them.

These permissions are design assumptions for the simulated portal.

## 5. Data Description

The supplied practice dataset contains 24 synthetic records and five fields:

- `application_id`
- `role`
- `status`
- `submitted_date`
- `reviewer_role`

The original field names and values are preserved.

## 6. Validation Results

Three required validation cases were performed:

| Test | Description              | Result |
| T01  | Normal input               | PASS |
| T02  | Missing input file         | PASS |
| T03  | Invalid application status | PASS |

An additional date-format check identified invalid date examples in the supplied dataset.

## 7. Assumptions

- All supplied records are synthetic practice data.
- Application statuses are limited to pending, open, and closed.
- Recruiters are allowed to update application statuses.
- Viewers have read-only access.
- Candidates can submit applications.
- These permissions are proposed for the practice workflow and are not supplied system rules.

## 8. Limitations

- The project uses CSV files rather than a live database.
- No actual recruitment portal or user authentication system is implemented.
- The supplied submitted_date values do not follow the expected ISO date/time format.
- The workflow is a design and validation prototype.

## 9. How to Run

Activate the Python virtual environment and install Pandas:

`pip install pandas`

Run the scripts from the main project directory:

`python workflow.py`

`python validation.py`

`python test_missing_input.py`

`python test_invalid_status.py`

## 10. Conclusion

The project demonstrates a basic candidate workflow, role-based permission design, data inspection, validation testing, and database schema documentation using Python, CSV, and SQL.

## Recruitment Portal API

### Overview
A simulated recruitment portal API built using Python and FastAPI. It supports creating applications, listing application records, and updating application statuses.

### Technologies Used
- Python
- FastAPI
- Uvicorn
- Pydantic
- CSV

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Check API status |
| POST | /applications | Create an application |
| GET | /applications | List all applications |
| PATCH | /applications/{application_id}/status | Update application status |

### Validation Results

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Duplicate application ID | 409 Conflict | Passed |
| Invalid status transition | 400 Bad Request | Passed |
| Viewer permission restriction | 403 Forbidden | Passed |
| Successful status update | 200 OK | Passed |

### Status Workflow

- pending → open
- pending → closed
- open → closed

Closed applications cannot be reopened.

### Setup and Execution

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the API from the project root:

```bash
uvicorn api.main:app --reload
```

5. Open the interactive API documentation:

http://127.0.0.1:8000/docs

### Input Data

The API loads the supplied synthetic records from `input/practice-data.csv`.

New application records can also be created through the POST endpoint.

### Assumptions and Limitations

- All records are synthetic practice data.
- Recruiter and viewer permissions are simulated, not real authentication.
- Application records are stored in memory. Changes made through the API are lost when the server restarts.
- The original CSV file is preserved.
- Existing placeholder date values in the supplied CSV are retained as text.
- The API is intended for local demonstration and testing, not production use.
