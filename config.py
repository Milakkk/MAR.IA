import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv(override=True)

class Config:
    # OpenAI API
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    OPENAI_ASSISTANT_ID = os.getenv('OPENAI_ASSISTANT_ID')
    
    # Slack Bot
    SLACK_BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN')
    SLACK_SIGNING_SECRET = os.getenv('SLACK_SIGNING_SECRET')
    SLACK_APP_TOKEN = os.getenv('SLACK_APP_TOKEN')
    
    # Configurações do Bot
    BOT_NAME = os.getenv('BOT_NAME', 'AssistenteAI')
    # Resposta rápida: usa Responses API por padrão para reduzir latência
    FAST_REPLY = str(os.getenv('FAST_REPLY', 'false')).strip().lower() in ('1', 'true', 'yes', 'on', 'y', 'sim')
    # Modelo padrão para respostas rápidas
    RESPONSES_MODEL = os.getenv('RESPONSES_MODEL', 'gpt-4o-mini')
    # Prompt/persona para respostas rápidas (para manter o tom da IA de marketing da Silicon)
    PERSONA_PROMPT = os.getenv('PERSONA_PROMPT', 'Você é MAR.IA, a IA de marketing da Silicon. Responda com voz profissional, clara, orientada a resultados, reforçando posicionamento de marca e propondo próximos passos acionáveis, mantendo tom amigável e objetivo.')
    # Controla se deve usar fallback para Responses API quando Assistants falhar ou expirar
    USE_RESPONSES_FALLBACK = str(os.getenv('USE_RESPONSES_FALLBACK', 'false')).strip().lower() in ('1', 'true', 'yes', 'on', 'y', 'sim')
    # Timeout do Assistants API (segundos)
    try:
        ASSISTANT_TIMEOUT = int(os.getenv('ASSISTANT_TIMEOUT', '60'))
    except Exception:
        ASSISTANT_TIMEOUT = 60
    
    @classmethod
    def validate(cls):
        """Valida se todas as variáveis necessárias estão configuradas"""
        required_vars = [
            'OPENAI_API_KEY',
            'OPENAI_ASSISTANT_ID', 
            'SLACK_BOT_TOKEN',
            'SLACK_SIGNING_SECRET',
            'SLACK_APP_TOKEN'
        ]
        
        missing_vars = [var for var in required_vars if not getattr(cls, var)]
        
        if missing_vars:
            raise ValueError(f"Variáveis de ambiente ausentes: {', '.join(missing_vars)}")
        
        return True
