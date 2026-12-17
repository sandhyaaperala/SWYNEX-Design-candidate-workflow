
from fastapi import FastAPI, HTTPException
from api.models import Application, StatusUpdate
import csv
from pathlib import Path

app = FastAPI(title="Recruitment Portal API")

# Temporary storage for application records
# Locate the supplied CSV file
CSV_FILE = Path(__file__).resolve().parent.parent / "input" / "practice-data.csv"


# Load existing applications from CSV
def load_applications():

    records = {}

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            records[row["application_id"]] = row

    return records


applications = load_applications()


@app.get("/")
def home():
    return {
        "message": "Recruitment Portal API is running"
    }


@app.post("/applications", status_code=201)
def create_application(application: Application):

    if application.application_id in applications:
        raise HTTPException(
            status_code=409,
            detail="Application ID already exists"
        )

    new_application = application.model_dump()
    new_application["submitted_date"] = application.submitted_date.isoformat()

    applications[application.application_id] = new_application

    return {
        "message": "Application created successfully",
        "application": new_application
    }

@app.get("/applications")
def list_applications():

    return {
        "total": len(applications),
        "applications": list(applications.values())
    }

@app.patch("/applications/{application_id}/status")
def update_application_status(
    application_id: str,
    update: StatusUpdate
):

    # Check whether the application exists
    if application_id not in applications:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    # Only recruiters can update status
    if update.actor_role != "recruiter":
        raise HTTPException(
            status_code=403,
            detail="Viewers are not allowed to update status"
        )

    current_status = applications[application_id]["status"]
    new_status = update.status

    # Define allowed status transitions
    allowed_transitions = {
        "pending": ["open", "closed"],
        "open": ["closed"],
        "closed": []
    }

    if new_status not in allowed_transitions[current_status]:
        raise HTTPException(
            status_code=400,
            detail="This status transition is not allowed"
        )

    applications[application_id]["status"] = new_status

    return {
        "message": "Application status updated successfully",
        "application": applications[application_id]
    }

