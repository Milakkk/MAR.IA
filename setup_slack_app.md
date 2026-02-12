# 🚀 Guia de Configuração do App do Slack

Este guia te ajudará a configurar o app do Slack necessário para o bot funcionar.

## 📋 Passo a Passo

### 1. Criar o App do Slack

1. Acesse [api.slack.com/apps](https://api.slack.com/apps)
2. Clique em "Create New App"
3. Escolha "From scratch"
4. Dê um nome ao seu app (ex: "AssistenteAI")
5. Selecione seu workspace

### 2. Configurar Permissões OAuth

1. No menu lateral, vá para "OAuth & Permissions"
2. Em "Scopes", adicione as seguintes permissões:

#### Bot Token Scopes:
- `chat:write` - Enviar mensagens como o bot
- `im:history` - Ver mensagens em DMs
- `im:read` - Ver informações sobre DMs
- `channels:history` - Ver mensagens em canais públicos
- `app_mentions:read` - Ver quando o bot é mencionado

3. Clique em "Install to Workspace"
4. Copie o **Bot User OAuth Token** (começa com `xoxb-`)

### 3. Configurar Eventos

1. No menu lateral, vá para "Event Subscriptions"
2. Ative "Enable Events"
3. Em "Request URL", deixe vazio por enquanto
4. Em "Subscribe to bot events", adicione:
   - `message.im` - Mensagens diretas
   - `app_mention` - Menções ao bot

### 4. Ativar Socket Mode

1. No menu lateral, vá para "Socket Mode"
2. Ative "Enable Socket Mode"
3. Dê um nome ao seu app (ex: "assistente-ai")
4. Copie o **App-Level Token** (começa com `xapp-`)

### 5. Configurar Informações Básicas

1. No menu lateral, vá para "Basic Information"
2. Em "Display Information", configure:
   - App Name: Nome do seu bot
   - Short Description: Descrição breve
   - App Icon: Ícone personalizado (opcional)

### 6. Configurar Interações

1. No menu lateral, vá para "Interactivity & Shortcuts"
2. Ative "Interactivity"
3. Em "Request URL", deixe vazio por enquanto

### 7. Configurar Slash Commands (Opcional)

1. No menu lateral, vá para "Slash Commands"
2. Clique em "Create New Command"
3. Configure:
   - Command: `/assistente`
   - Request URL: deixe vazio
   - Short Description: "Falar com o assistente AI"
   - Usage Hint: "Digite sua pergunta"

## 🔑 Tokens Necessários

Após a configuração, você precisará destes tokens:

```env
SLACK_BOT_TOKEN=xoxb-...          # Bot User OAuth Token
SLACK_SIGNING_SECRET=...          # Signing Secret (Basic Information)
SLACK_APP_TOKEN=xapp-...          # App-Level Token (Socket Mode)
```

## ✅ Verificação

Para verificar se tudo está configurado corretamente:

1. **Permissões**: Todas as permissões OAuth estão ativas
2. **Eventos**: Os eventos estão inscritos
3. **Socket Mode**: Está ativo
4. **Tokens**: Todos os tokens estão copiados

## 🚨 Problemas Comuns

### Bot não responde:
- Verifique se as permissões OAuth estão corretas
- Confirme se o Socket Mode está ativo
- Valide se os tokens estão corretos

### Erro de permissão:
- Verifique se o bot foi instalado no workspace
- Confirme se as permissões foram concedidas
- Reinstale o app se necessário

### Eventos não funcionam:
- Verifique se os eventos estão inscritos
- Confirme se as permissões correspondem aos eventos

## 🔄 Atualizações

Após fazer mudanças na configuração:
1. Reinstale o app no workspace
2. Verifique se as novas permissões foram aplicadas
3. Teste as funcionalidades novamente

## 📱 Testando o Bot

1. **Mensagem Direta:**
   - Abra uma DM com o bot
   - Digite uma mensagem
   - O bot deve responder

2. **Menção em Canal:**
   - Mencione o bot em um canal: `@SeuBot`
   - Digite uma pergunta
   - O bot deve responder no canal

## 🎯 Próximos Passos

Após configurar o app do Slack:
1. Configure as variáveis de ambiente
2. Execute o bot
3. Teste as funcionalidades
4. Monitore os logs
5. Ajuste configurações conforme necessário
