# Instrucoes de Execucao

## Pré-requisitos

- Python 3.10+ (testado com Python 3.14.9).
- Ambiente virtual `.venv` na raiz do projeto.
- Dependencias listadas em `requirements.txt`: `cryptography` e `pytest`.

## 1. Criar e ativar o ambiente virtual

No Windows (PowerShell ou cmd):

```powershell
cd C:\Users\Hawk\Documents\project-cyber
python -m venv .venv
.\.venv\Scripts\activate
```

No Git Bash / terminal do Hermes:

```bash
cd C:/Users/Hawk/Documents/project-cyber
python -m venv .venv
source .venv/Scripts/activate
```

## 2. Instalar dependencias

Com o ambiente virtual ativado:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 3. Verificar instalacao

```powershell
python -c "import cryptography; print('cryptography OK')"
python -c "import pytest; print('pytest OK')"
```

## 4. Executar o Ransomware Simulado

Com o ambiente virtual ativado, na raiz do projeto:

```powershell
python ransomware/simulacao.py
```

Fluxo esperado:
1. Escolha "1 - Gerar arquivos de teste" (cria arquivos .txt em `ransomware/arquivos_teste/`).
2. Escolha "2 - Gerar e salvar chave criptografica" (gera `chave.secret` localmente).
3. Escolha "3 - Criptografar arquivos de teste" (cifra os arquivos).
4. Escolha "4 - Descriptografar arquivos de teste" (restaura os arquivos).
5. Escolha "5 - Verificar integridade" (confirma que o conteudo original foi recuperado).
6. Escolha "0 - Sair".

Todos os arquivos ficam dentro de `ransomware/arquivos_teste/`. Nenhum arquivo
fora do laboratorio e modificado.

## 5. Executar o Keylogger Educacional

Com o ambiente virtual ativado:

```powershell
python keylogger/simulacao.py
```

Fluxo esperado:
1. Uma janela Tkinter se abre.
2. Clique em "Autorizar e Iniciar" e confirme a autorizacao.
3. Digite no campo de texto (somente o digitado aqui sera registrado).
4. Clique em "Finalizar Captura" para encerrar.
5. Clique em "Visualizar Registros" para ver o arquivo TXT.
6. Os registros tambem sao impressos no terminal ao encerrar.

Os logs ficam em `keylogger/logs/registro.txt`. Nao ha captura global de teclado.

## 6. Executar os Testes Automatizados

Com o ambiente virtual ativado:

```powershell
python -m pytest testes/ -v
```

Esperado: todos os testes passando (ver relatorio de execucao na secao de testes).

## 7. Caminhos (Windows)

- Raiz do projeto: `C:\Users\Hawk\Documents\project-cyber`
- Ambiente virtual: `C:\Users\Hawk\Documents\project-cyber\.venv`
- Chave criptografica: `C:\Users\Hawk\Documents\project-cyber\ransomware\chave.secret`
- Arquivos de teste: `C:\Users\Hawk\Documents\project-cyber\ransomware\arquivos_teste\`
- Logs do keylogger: `C:\Users\Hawk\Documents\project-cyber\keylogger\logs\registro.txt`

## 8. Observacoes

- Execute sempre dentro do diretorio do projeto para que os caminhos relativos funcionem.
- Não remova nem mova o arquivo `chave.secret` enquanto houver arquivos cifrados,
  pois ele e necessario para descriptografar.
- Este projeto e exclusivo para fins educacionais. Nao use para acessar ou
  modificar arquivos de terceiros.
