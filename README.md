# Bot do Slack com OpenAI Assistant

Este projeto implementa um bot do Slack que integra com a OpenAI API para fornecer assistência inteligente aos usuários da organização através de mensagens diretas (DMs) e menções em canais.

## 🚀 Funcionalidades

- **Mensagens Diretas (DMs)**: Usuários podem conversar diretamente com o bot
- **Menções em Canais**: O bot responde quando mencionado em canais
- **Integração OpenAI**: Utiliza seu assistente personalizado da OpenAI
- **Conversas Persistentes**: Mantém contexto das conversas por usuário
- **Logging Completo**: Monitoramento de todas as interações

## 📋 Pré-requisitos

- Python 3.8+
- Conta na OpenAI com API key
- Assistente criado na OpenAI
- App do Slack configurado

## 🛠️ Instalação

1. **Clone o repositório e instale as dependências:**
```bash
pip install -r requirements.txt
```

2. **Configure as variáveis de ambiente:**
   - Copie o arquivo `env_example.txt` para `.env`
   - Preencha com suas credenciais

3. **Configure o App do Slack:**
   - Acesse [api.slack.com/apps](https://api.slack.com/apps)
   - Crie um novo app ou use um existente
   - Configure as permissões necessárias

## ⚙️ Configuração do Slack

### Permissões OAuth necessárias:
- `chat:write` - Enviar mensagens
- `im:history` - Ler mensagens diretas
- `im:read` - Acessar DMs
- `channels:history` - Ler mensagens de canais
- `app_mentions:read` - Responder a menções

### Eventos necessários:
- `message.im` - Mensagens diretas
- `app_mention` - Menções ao bot

### Socket Mode:
- Ative o Socket Mode no seu app
- Use o token `xapp-` para `SLACK_APP_TOKEN`

## 🔑 Configuração da OpenAI

1. **Obtenha sua API Key:**
   - Acesse [platform.openai.com](https://platform.openai.com)
   - Vá para API Keys
   - Crie uma nova chave

2. **Crie um Assistente:**
   - Vá para [platform.openai.com/assistants](https://platform.openai.com/assistants)
   - Crie um novo assistente
   - Copie o ID do assistente

3. **Configure as variáveis:**
```env
OPENAI_API_KEY=sk-...
OPENAI_ASSISTANT_ID=asst_...
```

## 🚀 Execução

```bash
python slack_bot.py
```

## 📱 Como Usar

### Mensagens Diretas:
1. Abra uma DM com o bot
2. Digite sua mensagem
3. O bot responderá usando seu assistente OpenAI

### Menções em Canais:
1. Mencione o bot em qualquer canal: `@SeuBot`
2. Digite sua pergunta
3. O bot responderá no canal

## 🔧 Estrutura do Projeto

```
├── slack_bot.py          # Bot principal do Slack
├── openai_client.py      # Cliente da OpenAI API
├── config.py             # Configurações e validação
├── requirements.txt      # Dependências Python
├── env_example.txt      # Exemplo de variáveis de ambiente
└── README.md            # Esta documentação
```

## 📊 Monitoramento

O bot inclui logging completo para:
- Mensagens recebidas
- Criação de threads
- Execução de assistentes
- Erros e exceções

## 🚨 Solução de Problemas

### Erro de configuração:
- Verifique se todas as variáveis de ambiente estão definidas
- Valide as credenciais da OpenAI e Slack

### Bot não responde:
- Verifique se o Socket Mode está ativo
- Confirme as permissões OAuth
- Verifique os logs para erros

### Erro da OpenAI:
- Valide sua API key
- Confirme o ID do assistente
- Verifique o saldo da sua conta OpenAI

## 🔒 Segurança

- Nunca compartilhe suas chaves de API
- Use variáveis de ambiente para credenciais
- Monitore o uso da API OpenAI
- Configure rate limits se necessário

## 📈 Próximos Passos

- [ ] Adicionar autenticação de usuários
- [ ] Implementar rate limiting
- [ ] Adicionar métricas de uso
- [ ] Interface de administração
- [ ] Suporte a múltiplos assistentes

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.

## 🆘 Suporte

Para dúvidas ou problemas:
- Abra uma issue no GitHub
- Consulte a documentação da OpenAI
- Verifique a documentação do Slack API
