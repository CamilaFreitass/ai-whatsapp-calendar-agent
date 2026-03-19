from fastapi import APIRouter, Form
from fastapi.responses import Response
from app.services.agent_services import interpret_message

router = APIRouter()

@router.post("/webhook/whatsapp")
async def whatsapp_webhook(
    Body: str = Form(...),
    From: str = Form(None)
):

    print("Mensagem recebida:", Body)
    print("De:", From)

    result = interpret_message(Body)

    response_message = "✅ Evento criado com sucesso!"

    twiml = f"""
    <Response>
        <Message>{response_message}</Message>
    </Response>
    """

    return Response(content=twiml, media_type="application/xml")

