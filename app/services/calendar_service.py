# camada de execução (tools) do agente: aqui que a decisão do LLM vira efeito real no mundo
# (cria evento no Google Calendar)
import requests
import datetime
import json
from google.oauth2.credentials import Credentials

SCOPES = ["https://www.googleapis.com/auth/calendar"]

# responsável por autenticação com o Google
def load_credentials():
    # carrega credenciais do arquivo token.json
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    # verifica se o token experirou
    if creds.expired and creds.refresh_token:
        from google.auth.transport.requests import Request
        creds.refresh(Request())
    # retorna o objeto de credenciais válidas
    return creds

# função principal: criar evento -> essa é a tool do agente
def create_event(title, date, time, duration):
    # autenticação -> garante o token válido antes de chamar a API
    creds = load_credentials()
    # cria um datetime no padrão ISO
    start_datetime = datetime.datetime.fromisoformat(f"{date}T{time}:00")
    # calcula o horário final
    end_datetime = start_datetime + datetime.timedelta(minutes=duration or 60)
    # estrutura esperada pela API do Google Calendar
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
    # metadados da requisição HTTP
    headers = {
        "Authorization": f"Bearer {creds.token}",
        "Content-Type": "application/json"
    }
    # método POST para criar evento no Google Calendar
    response = requests.post(
        "https://www.googleapis.com/calendar/v3/calendars/primary/events",
        headers=headers,
        data=json.dumps(event),
        timeout=20
    )
    # se status != 200-299 -> lança exceção
    response.raise_for_status()
    # retorna resposta da API como dict
    return response.json()