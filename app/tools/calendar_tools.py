from app.services.calendar_service import create_event

def create_calendar_event(title, date, time, duration):

    print("Criando evento no Google Calendar...")

    event = create_event(title, date, time, duration)

    return {
        "status": "event_created",
        "event_id": event["id"],
        "link": event["htmlLink"]
    }