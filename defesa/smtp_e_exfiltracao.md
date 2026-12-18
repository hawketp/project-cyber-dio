# Envio de e-mail por SMTP e riscos de exfiltracao de dados

Documentacao tecnica sobre como funciona o envio de mensagens por SMTP,
por que ele e um vetor de exfiltracao e por que o laboratorio nao implementa
envio automatico de dados capturados.

## 1. O que e SMTP

SMTP (Simple Mail Transfer Protocol) e o protocolo padrao usado para enviar
mensagens de e-mail entre servidores e de clientes de e-mail para servidores.
Ele nao e usado para ler mensagens (isso e feito por IMAP ou POP3), apenas
para transmitir/enviar.

Fluxo simplificado de envio:
1. O cliente (remetente) se conecta a um servidor SMTP (geralmente porta 25,
   465 com SSL/TLS ou 587 com STARTTLS).
2. O cliente se identifica (HELO/EHLO) e, quando necessario, se autentica
   com usuario e senha (SMTP AUTH).
3. O cliente informa remetente (MAIL FROM), destinatario (RCPT TO) e o
   corpo da mensagem (DATA).
4. O servidor valida, aceita ou rejeita e encaminha a mensagem para o
   servidor de destino ou para a caixa de mail local.

## 2. Credenciais nunca devem ficar no codigo

Nunca embarque senhas, tokens de aplicacao ou chaves de API diretamente no
codigo-fonte. Se o repositorio for publicado (mesmo que privado), essas
credenciais podem ser expostas. Use variaveis de ambiente, arquivos .env
nao versionados ou um gerenciador de segredos.

Exemplo de seguranca (nao implementado neste laboratorio):
```python
import os
SMTP_SENHA = os.getenv("SMTP_SENHA")  # obtido do ambiente, nao hardcodeado
```

## 3. SMTP como vetor de exfiltracao de dados

Exfiltracao e a saida nao autorizada de dados de um ambiente para um destino
externo controlado por um atacante. O e-mail por SMTP pode ser usado para
exfiltrar porque:

- Pode enviar arquivos anexados (logs, capturas de tela, bancos de dados,
  credenciais capturadas).
- Pode enviar o conteudo capturado no corpo da mensagem.
- Muitas redes corporativas permitem saida para servidores de e-mail, o que
  pode mascarar a exfiltracao como trafego legítimo.
- Um malware (incluindo um keylogger malicioso) pode se conectar a um
  servidor SMTP controlado pelo atacante e enviar teclas capturadas,
  senhas e arquivos periodicamente.

## 4. Por que este laboratorio NAO envia e-mails

- O desafio academico exige que nao haja envio automatico de teclas
  capturadas nem de informacoes pessoais.
- Enviar dados capturados por e-mail transformaria o simulador em uma
  ferramenta de espionagem, o que e proibido pelas regras do laboratorio.
- Nao ha servidor SMTP configurado, nem credenciais de e-mail no codigo.

## 5. Demonstracao opcional e segura (se desejar)

Se quiser demonstrar SMTP de forma independente e inofensiva, crie um
script separado que:

- Envie apenas uma mensagem fixa e nao sensivel (ex.: "teste de seguranca
  DIO - laboratorio educacional").
- Nao anexe logs nem dados capturados.
- Requeira autorizacao explicita do usuario antes de enviar.
- Use credenciais armazenadas apenas em variavel de ambiente, nunca no
  codigo.

## 6. Como se proteger contra exfiltracao por e-mail

- Bloqueie ou monitore saidas SMTP na firewall (portas 25, 465, 587)
  exceto para servidores de e-mail autorizados.
- Use DLP (Data Loss Prevention) para inspecionar anexos e conteudo de
  mensagens de saida.
- Autenticacao multifator (MFA) nas contas de e-mail.
- Audite logs de servidores de e-mail para envios fora do horario comercial
  ou para destinatarios externos desconhecidos.
- Treine usuarios para nao habilitar regras de encaminhamento automatico
  suspeitas.

## Conclusao

SMTP e um protocolo essencial e legítimo, mas tambem um canal possivel de
exfiltracao se usado por software malicioso. Este laboratorio demonstra os
conceitos de captura e criptografia sem implementar qualquer envio de dados
para fora do ambiente local, justamente para manter o carater exclusivamente
educacional e seguro.
