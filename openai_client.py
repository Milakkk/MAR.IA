import openai
from openai import OpenAI
from config import Config
import logging
import os

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
os.environ["OPENAI_API_KEY"] = Config.OPENAI_API_KEY
class OpenAIClient:
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.assistant_id = Config.OPENAI_ASSISTANT_ID

    def create_thread(self):
        """Cria uma nova thread para conversação"""
        try:
            thread = self.client.beta.threads.create()
            logger.info(f"Thread criada: {thread.id}")
            return thread.id
        except Exception as e:
            logger.error(f"Erro ao criar thread: {e}")
            raise

    def send_message(self, thread_id, message, files=None):
        """Envia uma mensagem para a thread"""
        try:
            # Prepara o conteúdo da mensagem
            content = []

            # Adiciona texto se houver
            if message and message.strip():
                content.append({
                    "type": "text",
                    "text": message  # CORRIGIDO: text deve ser string, não objeto
                })

            # Adiciona arquivos se houver
            if files:
                for file in files:
                    file_type = file.get('mimetype', '')
                    if file_type.startswith('image/'):
                        # Para imagens, adiciona como texto descritivo
                        content.append({
                            "type": "text",
                            "text": f"[IMAGEM ANEXADA: {file.get('name')} - {file.get('mimetype')} - Tamanho: {file.get('size', 0)} bytes]"
                        })
                    else:
                        # Para outros arquivos, adiciona como texto descritivo
                        content.append({
                            "type": "text",
                            "text": f"[ARQUIVO ANEXADO: {file.get('name')} - {file.get('mimetype')} - Tamanho: {file.get('size', 0)} bytes]"
                        })

            # Se não há conteúdo, usa mensagem padrão
            if not content:
                content.append({
                    "type": "text",
                    "text": "[Mensagem sem texto]"
                })

            response = self.client.beta.threads.messages.create(
                thread_id=thread_id,
                role="user",
                content=content
            )
            logger.info(f"Mensagem enviada para thread {thread_id}")
            return response.id
        except Exception as e:
            logger.error(f"Erro ao enviar mensagem: {e}")
            raise

    def run_assistant(self, thread_id):
        """Executa o assistente na thread"""
        try:
            run = self.client.beta.threads.runs.create(
                thread_id=thread_id,
                assistant_id=self.assistant_id
            )
            logger.info(f"Assistente executado: {run.id}")
            return run.id
        except Exception as e:
            logger.error(f"Erro ao executar assistente: {e}")
            raise

    def get_run_status(self, thread_id, run_id):
        """Verifica o status da execução do assistente"""
        try:
            run = self.client.beta.threads.runs.retrieve(
                thread_id=thread_id,
                run_id=run_id
            )
            return run.status
        except Exception as e:
            logger.error(f"Erro ao verificar status: {e}")
            raise

    def get_messages(self, thread_id):
        """Obtém as mensagens da thread"""
        try:
            messages = self.client.beta.threads.messages.list(thread_id=thread_id)
            return messages.data
        except Exception as e:
            logger.error(f"Erro ao obter mensagens: {e}")
            raise

    def get_latest_assistant_message(self, thread_id):
        """Obtém a última mensagem do assistente"""
        try:
            messages = self.get_messages(thread_id)
            # Filtra mensagens do assistente e pega a mais recente
            assistant_messages = [msg for msg in messages if msg.role == "assistant"]
            if assistant_messages:
                # Extrai o texto da mensagem
                content = assistant_messages[0].content
                if content and len(content) > 0:
                    if hasattr(content[0], 'text') and hasattr(content[0].text, 'value'):
                        return content[0].text.value
                    elif hasattr(content[0], 'text'):
                        return content[0].text
                return str(content[0]) if content else "Resposta vazia"
            return None
        except Exception as e:
            logger.error(f"Erro ao obter última mensagem do assistente: {e}")
            raise

    def generate_response(self, prompt: str, model: str | None = None) -> str:
        """Gera uma resposta diretamente usando a Responses API como fallback, aplicando persona quando configurada."""
        try:
            mdl = model or Config.RESPONSES_MODEL
            # Aplica persona para manter o tom da IA de marketing da Silicon
            final_prompt = f"{Config.PERSONA_PROMPT}\n\nUsuário: {prompt}\n\nMAR.IA:" if getattr(Config, 'PERSONA_PROMPT', None) else prompt
            resp = self.client.responses.create(model=mdl, input=final_prompt)
            # Tenta extrair via helper
            try:
                text = getattr(resp, "output_text", "") or ""
            except Exception:
                text = ""
            # Fallback para estrutura raw
            if not text:
                try:
                    if hasattr(resp, "output") and resp.output:
                        for item in resp.output:
                            if getattr(item, "type", None) == "message":
                                if item.content and getattr(item.content[0], "type", None) == "text":
                                    t = item.content[0].text
                                    text = t.value if hasattr(t, "value") else str(t)
                                    break
                except Exception:
                    pass
            if text:
                logger.info("Resposta via Responses API gerada")
                return text
            logger.error("Responses API não retornou conteúdo de texto")
            return "Desculpe, ocorreu um erro ao gerar resposta."
        except Exception as e:
            logger.error(f"Erro na Responses API: {e}")
            return "Desculpe, ocorreu um erro ao gerar resposta."

    def wait_for_completion(self, thread_id, run_id, timeout=60):
        """Aguarda a conclusão da execução do assistente"""
        import time

        start_time = time.time()
        while time.time() - start_time < timeout:
            status = self.get_run_status(thread_id, run_id)

            if status == "completed":
                logger.info("Assistente concluído com sucesso")
                return True
            elif status == "failed":
                logger.error("Execução do assistente falhou")
                return False
            elif status == "requires_action":
                logger.warning("Assistente requer ação")
                return False

            time.sleep(1)

        logger.error("Timeout aguardando conclusão do assistente")
        return False
