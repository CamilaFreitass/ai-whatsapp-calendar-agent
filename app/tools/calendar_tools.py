# camada de abstração entre o agente e a integração externa (Google Calendar)
# a ponte entre decisão e ação
from app.services.calendar_service import create_event

def create_calendar_event(title, date, time, duration):

    print("Criando evento no Google Calendar...")

    event = create_event(title, date, time, duration)
    # normalizando a resposta
    return {
        "status": "event_created",
        "event_id": event["id"],
        "link": event["htmlLink"]
    }