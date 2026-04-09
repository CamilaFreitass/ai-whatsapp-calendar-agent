# Pydantic: valida dados; converte tipos; garanti consistência.
from pydantic import BaseModel

class WhatsAppMessage(BaseModel):
    # a requisição deve ter um campo message do tipo string
    message: str