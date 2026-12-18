# Laboratorio de Ciberseguranca - Python (DIO)

Projeto academico de ciberseguranca simulando ransomware e keylogger em ambiente controlado e educacional.

## O que tem aqui

- **Ransomware simulado**: gera arquivos de teste, cifra e decifra com Fernet, com mensagem ficticia de resgate. Tudo dentro da pasta do laboratorio.
- **Keylogger educacional**: janela Tkinter que registra so o que voce digitar ali dentro, salvando em arquivo TXT. Sem captura global de teclado.
- **Defesa**: documento sobre ransomware, keylogger e como se proteger (MFA, backup 3-2-1, antivirus, firewall, phishing, etc).

## Como executar

```powershell
cd C:\Users\Hawk\Documents\project-cyber
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
```

### Ransomware

```powershell
python ransomware/simulacao.py
```

### Keylogger

```powershell
python keylogger/simulacao.py
```

## Aviso

Este projeto e exclusivo para fins educacionais. Nao use para atacar, cifrar ou capturar teclado de terceiros sem autorizacao.
