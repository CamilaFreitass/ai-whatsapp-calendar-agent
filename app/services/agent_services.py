# Cérebro do agente
# persing de linguagem natural -> decisão -> ação real no sistema
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from app.tools.calendar_tools import create_calendar_event
from datetime import datetime


load_dotenv()

# cria cliente da API
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# a função recebe a mensagem, prompt é enviado ao modelo e o modelo extrai linguagem natural em JSON
def interpret_message(message: str):
    today = datetime.now().strftime("%Y-%m-%d")
    prompt = f"""
        Hoje é {today}
        
        Um usuário enviou a seguinte mensagem:

        "{message}"

        Se o usuário estiver tentando marcar uma reunião,
        retorne um JSON no formato:

        {{
          "action": "create_event",
          "title": "...",
          "date": "...",
          "time": "...",
          "duration": 60
        }}
        
        Se o usuário mencionar "amanhã", calcule a data correta com base em hoje.

        Caso contrário retorne:

        {{
          "action": "none"
        }}

        Retorne apenas JSON.
        """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Você é um agente que decide ações."},
            {"role": "user", "content": prompt}
        ]
    )
    # extração da resposta -> pega o texto retornado pelo modelo
    content = response.choices[0].message.content
    # limpeza de output -> remove formatação de código do LLM
    cleaned = content.replace("```json", "").replace("```", "").strip()

    decision = json.loads(cleaned)

    print("Decisão do agente:", decision)

    if decision["action"] == "create_event":
        return create_calendar_event(
            decision["title"],
            decision["date"],
            decision["time"],
            decision["duration"]
        )

    return {"status": "no_action"}