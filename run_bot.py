#!/usr/bin/env python3
"""
Script para executar o bot do Slack com OpenAI Assistant
"""

import sys
import os
import logging
from pathlib import Path

# Adiciona o diretório atual ao path
sys.path.append(str(Path(__file__).parent))

try:
    from slack_bot import SlackBot
    from config import Config
    
    # Configuração de logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('bot.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    logger = logging.getLogger(__name__)
    
    def main():
        """Função principal para executar o bot"""
        try:
            logger.info("🚀 Iniciando bot do Slack com OpenAI Assistant...")
            
            # Valida as configurações
            Config.validate()
            logger.info("✅ Configurações validadas com sucesso!")
            
            # Cria e inicia o bot
            bot = SlackBot()
            logger.info("🤖 Bot criado com sucesso!")
            
            # Inicia o bot
            bot.start()
            
        except ValueError as e:
            logger.error(f"❌ Erro de configuração: {e}")
            logger.error("💡 Verifique o arquivo .env e as variáveis de ambiente")
            sys.exit(1)
            
        except KeyboardInterrupt:
            logger.info("🛑 Bot interrompido pelo usuário")
            sys.exit(0)
            
        except Exception as e:
            logger.error(f"💥 Erro inesperado: {e}")
            sys.exit(1)
    
    if __name__ == "__main__":
        main()
        
except ImportError as e:
    print(f"❌ Erro ao importar módulos: {e}")
    print("💡 Certifique-se de que todas as dependências estão instaladas:")
    print("   pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"💥 Erro inesperado: {e}")
    sys.exit(1)
