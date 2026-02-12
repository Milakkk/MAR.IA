from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from openai_client import OpenAIClient
from config import Config
import logging
import json
from datetime import datetime

# Configuração de logging mais detalhada
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SlackBot:
    def __init__(self):
        self.app = App(
            token=Config.SLACK_BOT_TOKEN,
            signing_secret=Config.SLACK_SIGNING_SECRET
        )
        self.openai_client = OpenAIClient()
        self.user_threads = {}  # Armazena threads por usuário
        self.setup_event_handlers()
    
    def setup_event_handlers(self):
        """Configura os handlers de eventos do Slack"""
        
        @self.app.event("message")
        def handle_message(event, say):
            """Handler para mensagens recebidas"""
            try:
                # Log detalhado de TODA mensagem recebida
                print(f"\n🔔 MENSAGEM RECEBIDA:")
                print(f"   Tipo: {event.get('type')}")
                print(f"   Canal: {event.get('channel')}")
                print(f"   Usuário: {event.get('user')}")
                print(f"   Texto: {event.get('text', '')}")
                print(f"   Tipo de Canal: {event.get('channel_type')}")
                print(f"   Subtype: {event.get('subtype')}")
                print(f"   Timestamp: {event.get('ts')}")
                
                # Verifica se tem arquivos anexados
                if 'files' in event:
                    print(f"   📎 ARQUIVOS ANEXADOS:")
                    for file in event['files']:
                        print(f"      - Nome: {file.get('name')}")
                        print(f"      - Tipo: {file.get('mimetype')}")
                        print(f"      - Tamanho: {file.get('size')} bytes")
                        print(f"      - URL: {file.get('url_private')}")
                
                print(f"   Evento completo: {json.dumps(event, indent=2)}")
                
                # Verifica se é uma mensagem direta (DM)
                if event.get("channel_type") == "im":
                    user_id = event.get("user")
                    message_text = event.get("text", "")
                    
                    # Processa texto + arquivos
                    if message_text.strip() or 'files' in event:
                        print(f"   ✅ É uma DM! Processando...")
                        logger.info(f"Mensagem recebida de {user_id}: {message_text}")
                        
                        # Processa a mensagem com o assistente OpenAI
                        response = self.process_message_with_assistant(user_id, message_text, event.get('files', []))
                        
                        # Envia a resposta
                        say(text=response)
                        print(f"   🤖 Resposta enviada: {response[:100]}...")
                    else:
                        print("   ❌ Mensagem vazia e sem arquivos, ignorando...")
                        return
                    
                else:
                    print(f"   ❌ Não é uma DM, ignorando...")
                    
            except Exception as e:
                print(f"   💥 ERRO ao processar mensagem: {e}")
                logger.error(f"Erro ao processar mensagem: {e}")
                say(text="Desculpe, ocorreu um erro ao processar sua mensagem. Tente novamente.")
        
        @self.app.event("app_mention")
        def handle_app_mention(event, say):
            """Handler para menções ao bot em canais"""
            try:
                print(f"\n🔔 MENCÃO RECEBIDA:")
                print(f"   Canal: {event.get('channel')}")
                print(f"   Usuário: {event.get('user')}")
                print(f"   Texto: {event.get('text', '')}")
                
                # Verifica se tem arquivos anexados
                if 'files' in event:
                    print(f"   📎 ARQUIVOS ANEXADOS:")
                    for file in event['files']:
                        print(f"      - Nome: {file.get('name')}")
                        print(f"      - Tipo: {file.get('mimetype')}")
                        print(f"      - Tamanho: {file.get('size')} bytes")
                
                user_id = event.get("user")
                message_text = event.get("text", "")
                
                # Remove a menção ao bot
                message_text = message_text.replace(f"<@{self.app.client.auth_test()['user_id']}>", "").strip()
                
                if not message_text and 'files' not in event:
                    print("   🤖 Respondendo com saudação...")
                    say(text="Olá! Como posso ajudar você hoje?")
                    return
                
                print(f"   ✅ Processando menção...")
                logger.info(f"Bot mencionado por {user_id}: {message_text}")
                
                # Processa a mensagem com o assistente OpenAI
                response = self.process_message_with_assistant(user_id, message_text, event.get('files', []))
                
                # Envia a resposta
                say(text=response)
                print(f"   🤖 Resposta enviada: {response[:100]}...")
                
            except Exception as e:
                print(f"   💥 ERRO ao processar menção: {e}")
                logger.error(f"Erro ao processar menção: {e}")
                say(text="Desculpe, ocorreu um erro ao processar sua mensagem. Tente novamente.")
        
        # Handler para TODOS os eventos (debug)
        @self.app.middleware
        def log_request(logger, body, next):
            print(f"\n📡 EVENTO RECEBIDO: {body.get('type', 'unknown')}")
            print(f"   Body: {json.dumps(body, indent=2)}")
            return next()
    
    def process_message_with_assistant(self, user_id, message, files=None):
        """Processa uma mensagem usando o assistente OpenAI"""
        try:
            print(f"   🧠 Processando com OpenAI...")
            
            # Modo de resposta rápida: usa Responses API direto para reduzir latência
            if Config.FAST_REPLY:
                # Apenas usa o fluxo rápido se explicitamente ativado
                fast_text = self.openai_client.generate_response(message)
                if fast_text and fast_text.strip():
                    return fast_text
            # Se por algum motivo vier vazio, cai para o fluxo do Assistants API
            
            # Prepara o conteúdo para enviar ao assistente
            content_parts = []
            
            # Adiciona texto se houver
            if message.strip():
                content_parts.append({
                    "type": "text",
                    "text": {
                        "value": message,
                        "annotations": []
                    }
                })
            
            # Adiciona arquivos se houver
            if files:
                print(f"   📎 Processando {len(files)} arquivo(s)...")
                for file in files:
                    file_type = file.get('mimetype', '')
                    if file_type.startswith('image/'):
                        print(f"      🖼️ Imagem detectada: {file.get('name')}")
                        # Para imagens, adiciona informação sobre o arquivo
                        content_parts.append({
                            "type": "text",
                            "text": {
                                "value": f"[IMAGEM ANEXADA: {file.get('name')} - {file.get('mimetype')}]",
                                "annotations": []
                            }
                        })
                    else:
                        print(f"      📄 Arquivo detectado: {file.get('name')} ({file_type})")
                        content_parts.append({
                            "type": "text",
                            "text": {
                                "value": f"[ARQUIVO ANEXADO: {file.get('name')} - {file.get('mimetype')}]",
                                "annotations": []
                            }
                        })
            
            # Se não há conteúdo, retorna mensagem de erro
            if not content_parts:
                return "Desculpe, não consegui processar sua mensagem. Tente enviar texto ou uma imagem."
            
            # Obtém ou cria uma thread para o usuário
            if user_id not in self.user_threads:
                thread_id = self.openai_client.create_thread()
                self.user_threads[user_id] = thread_id
                print(f"   🧵 Nova thread criada para usuário {user_id}: {thread_id}")
                logger.info(f"Nova thread criada para usuário {user_id}: {thread_id}")
            else:
                thread_id = self.user_threads[user_id]
                print(f"   🧵 Usando thread existente: {thread_id}")
            
            # Envia a mensagem para a thread
            self.openai_client.send_message(thread_id, message, files)
            print(f"   📤 Mensagem enviada para thread")
            
            # Executa o assistente
            run_id = self.openai_client.run_assistant(thread_id)
            print(f"   🚀 Assistente executado: {run_id}")
            
            # Aguarda a conclusão (reduzir timeout para melhorar latência e cair mais rápido no fallback)
            if self.openai_client.wait_for_completion(thread_id, run_id, timeout=Config.ASSISTANT_TIMEOUT):
                response = self.openai_client.get_latest_assistant_message(thread_id)
                if response:
                    return response
                else:
                    print(f"   ❌ Nenhuma resposta do assistente")
                    # Fallback opcional somente se habilitado
                    if Config.USE_RESPONSES_FALLBACK:
                        return self.openai_client.generate_response(message)
                    return "Desculpe, não obtive resposta suficiente do assistente."
            else:
                print(f"   ❌ Assistente não concluiu (failed/timeout)")
                # Fallback opcional somente se habilitado
                if Config.USE_RESPONSES_FALLBACK:
                    return self.openai_client.generate_response(message)
                return "Desculpe, o assistente está indisponível no momento. Tente novamente em instantes."

        except Exception as e:
            print(f"   💥 ERRO ao processar com assistente: {e}")
            logger.error(f"Erro ao processar mensagem com assistente: {e}")
            return "Desculpe, ocorreu um erro interno. Tente novamente mais tarde."
    
    def start(self):
        """Inicia o bot do Slack"""
        try:
            print("🚀 Iniciando bot do Slack...")
            logger.info("Iniciando bot do Slack...")
            
            # Valida as configurações
            Config.validate()
            print("✅ Configurações validadas com sucesso!")
            
            # Inicia o handler do Socket Mode
            handler = SocketModeHandler(self.app, Config.SLACK_APP_TOKEN)
            print("🤖 Bot iniciado com sucesso!")
            print("📱 Aguardando mensagens...")
            print("📸 Suporte a fotos e arquivos ativado!")
            logger.info("Bot iniciado com sucesso!")
            
            # Inicia o handler
            handler.start()
            
        except Exception as e:
            print(f"💥 Erro ao iniciar bot: {e}")
            logger.error(f"Erro ao iniciar bot: {e}")
            raise

if __name__ == "__main__":
    bot = SlackBot()
    bot.start()
