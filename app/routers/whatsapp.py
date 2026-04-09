# trecho responsável por preparar a camada de entrada da aplicação
from fastapi import APIRouter, Form
from fastapi.responses import Response
from app.services.agent_services import interpret_message

# como o agente recebe mensagens do WhatsApp (via Twillio)
# como essas mensagens vão ser encaminhadas para o "cérebro" (interpret_message)

# organiza as rotas -> separa responsabilidades
router = APIRouter()

# Webhook = endpoint que outro sistema chama automaticamente
@router.post("/webhook/whatsapp")
async def whatsapp_webhook(
    Body: str = Form(...),
    From: str = Form(None)
):

    print("Mensagem recebida:", Body)
    print("De:", From)
    # cérebro do agente - aqui acontece a mágica
    result = interpret_message(Body)

    response_message = "✅ Evento criado com sucesso!"

    twiml = f"""
    <Response>
        <Message>{response_message}</Message>
    </Response>
    """

    return Response(content=twiml, media_type="application/xml")

