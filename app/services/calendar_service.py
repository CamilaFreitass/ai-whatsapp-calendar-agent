import requests
import datetime
import json
from google.oauth2.credentials import Credentials

SCOPES = ["https://www.googleapis.com/auth/calendar"]


def load_credentials():

    creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if creds.expired and creds.refresh_token:
        from google.auth.transport.requests import Request
        creds.refresh(Request())

    return creds


def create_event(title, date, time, duration):

    creds = load_credentials()

    start_datetime = datetime.datetime.fromisoformat(f"{date}T{time}:00")
    end_datetime = start_datetime + datetime.timedelta(minutes=duration or 60)

    event = {
        "summary": title,
        "start": {
            "dateTime": start_datetime.isoformat(),
            "timeZone": "America/Sao_Paulo"
        },
        "end": {
            "dateTime": end_datetime.isoformat(),
            "timeZone": "America/Sao_Paulo"
        }
    }

    headers = {
        "Authorization": f"Bearer {creds.token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        "https://www.googleapis.com/calendar/v3/calendars/primary/events",
        headers=headers,
        data=json.dumps(event),
        timeout=20
    )

    response.raise_for_status()

    return response.json()