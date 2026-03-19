
# 🤖 Assistente de agendamento com IA via WhatsApp

Um agente de IA que recebe comandos via WhatsApp e cria eventos automaticamente no Google Calendar utilizando linguagem natural.

## Funcionalidades

- Criar eventos no Google Calendar via mensagem no WhatsApp
- Interpretação de Linguagem natural com LLM
- Integração com API do Google Calendar (OAuth2)
- Webhook com FastAPI
- Integração com Twilio (WhatsApp Sandbox)

## Arquitetura
```
Usuário (WhatsApp)
↓
Twilio API
↓
Webhook (FastAPI)
↓
Agent Service (LLM)
↓
Tool (Calendar)
↓
Google Calendar API
```
### Componentes

- FastAPI: servidor backend e webhook
- Agent Service: interpretação de mensagens com LLM
- Tools: execução de ações (ex: criar evento)
- Google Calendar API: persistência dos eventos
- Twilio: integração com WhatsApp
- ngrok: exposição do servidor local

## 📁 Estrutura do Projeto
```
app/
├── routers/
│   └── whatsapp.py
├── services/
│   ├── agent_services.py
│   └── calendar_service.py
├── tools/
│   └── calendar_tools.py
├── schemas/
│   └── message_schema.py
└── main.py
```

## ⚙️ Tecnologias

- Python 3.12
- FastAPI
- OpenAI API
- Google Calendar API
- Twilio API (WhatsApp)
- ngrok

## 🔐 Autenticação

O projeto utiliza OAuth2 para acessar o Google Calendar.

Arquivos importantes:

- credentials.json → credenciais da aplicação
- token.json → token de acesso do usuário

## Fluxo de execução

1. Usuário envia mensagem no WhatsApp
2. Twilio envia requisição para o webhook
3. FastAPI recebe a mensagem
4. Agent interpreta a intenção
5. Tool é acionada (create_event)
6. Evento é criado no Google Calendar
7. Resposta é enviada ao WhatsApp

## Como rodar o projeto

### 1. Clonar o repositório

git clone ...

### 2. Criar ambiente virtual

python -m venv venv
source venv/bin/activate

### 3. Instalar dependências

pip install -r requirements.txt

### 4. Configurar variáveis de ambiente

OPENAI_API_KEY=...

### 5. Rodar o servidor

uvicorn app.main:app --reload

### 6. Rodar ngrok

ngrok http 8000

### 7. Configurar webhook no Twilio

## Próximas melhorias

- Verificação de conflitos de agenda
- Sugestão automática de horários
- Listagem de eventos
- Cancelamento de reuniões
- Deploy em cloud 

## Decisões técnicas

- Uso de FastAPI pela performance e simplicidade
- Uso de Agent + Tools para separar lógica de decisão e execução
- Uso de requests em vez de googleapiclient devido a problemas de timeout
