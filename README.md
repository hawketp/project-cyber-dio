# 🛡️ Laboratorio de Ciberseguranca - Python (Desafio DIO)

Projeto academico de ciberseguranca desenvolvido em Python, com simuladores
educacionais de **ransomware** (criptografacao/descriptografacao de arquivos)
e **keylogger controlado** (captura restrita a janela de teste local).

Destinado a entregas academicas, portifolio no GitHub e estudo de tecnicas de
prevencao, deteccao e mitigacao de ameacas digitais.

> **AVISO:** Este e um laboratorio educacional. Todas as simulacoes funcionam
> exclusivamente dentro da pasta do projeto e nao implementam funcionalidades
> de malware operacional (sem captura global de teclado, sem persistencia,
> sem evasao de antivirus, sem exfiltracao de dados).

---

## 📋 Índice

1. [Descrição](#descrição)
2. [Objetivos educacionais](#objetivos-educacionais)
3. [Tecnologias utilizadas](#tecnologias-utilizadas)
4. [Bibliotecas necessárias](#bibliotecas-necessárias)
5. [Estrutura de pastas](#estrutura-de-pastas)
6. [Pré-requisitos](#pré-requisitos)
7. [Instalação](#instalação)
8. [Como executar o ransomware simulado](#como-executar-o-ransomware-simulado)
9. [Como executar o keylogger educacional](#como-executar-o-keylogger-educacional)
10. [Como executar os testes](#como-executar-os-testes)
11. [Resultados esperados](#resultados-esperados)
12. [Conceitos de segurança demonstrados](#conceitos-de-seguranca-demonstrados)
13. [Medidas de prevenção](#medidas-de-prevencao)
14. [Limitações do laboratório](#limitacoes-do-laboratorio)
15. [Aviso de uso exclusivamente educacional](#aviso-de-uso-exclusivamente-educacional)
16. [Conclusão](#conclusao)
17. [Referências oficiais](#referencias-oficiais)
18. [Licença](#licença)

---

## 📖 Descrição

Laboratorio pratico que demonstra, de forma segura e controlada, como funciona
a criptografia de arquivos (ransomware simulado) e como entradas de teclado
podem ser registradas (keylogger educacional), além de cobrir tecnicas de
defesa contra essas ameacas.

O projeto inclui:
- Simulador de ransomware com menu de terminal (Fernet).
- Keylogger educacional com interface Tkinter (janela local).
- Testes automatizados com pytest.
- Documentacao de defesa (analise de ameacas, prevencao, deteccao/mitigacao).
- GUI para executar, testar e documentar os conceitos.

---

## 🎯 Objetivos educacionais

- Entender como a criptografia e a descriptografacao funcionam.
- Ver na pratica o efeito de um ransomware sobre arquivos e como recupera-los.
- Compreender o que e um keylogger e por que captura de teclado e um risco.
- Aprender tecnicas de prevencao, deteccao e mitigacao de ameacas digitais.
- Praticar seguranca de diretorio (controle de acesso a arquivos).
- Desenvolver documentacao tecnica e testes automatizados.

---

## 💻 Tecnologias utilizadas

- **Python 3.14**
- **cryptography** (Fernet - criptografia simetrica)
- **tkinter** (interface grafica do keylogger)
- **pytest** (testes automatizados)

---

## 📚 Bibliotecas necessárias

| Biblioteca | Finalidade |
|------------|------------|
| cryptography | Geração de chave Fernet, criptografia e descriptografia de arquivos |
| pytest | Execução dos testes automatizados |

Todas estao listadas em `requirements.txt`.

---

## 📁 Estrutura de pastas

```
project-cyber/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── conftest.py
│
├── ransomware/
│   ├── __init__.py
│   ├── seguranca.py          # protecao de diretorio
│   ├── gerar_arquivos_teste.py
│   ├── criptografia.py       # gera/salva/carrega chave e cifra arquivos
│   ├── descriptografia.py    # decifra e restaura arquivos
│   ├── simulacao.py          # menu de terminal
│   ├── mensagem_resgate.txt  # mensagem fictícia de resgate
│   ├── arquivos_teste/       # arquivos fictícios (gerados pelo programa)
│   └── chave.secret          # chave local (nao commitada)
│
├── keylogger/
│   ├── __init__.py
│   ├── registro.py           # escrita/leitura de logs TXT
│   ├── simulacao.py          # interface Tkinter
│   └── logs/
│       ├── .gitkeep
│       └── registro.txt      # gerado na execucao (nao commitado)
│
├── defesa/
│   ├── analise_de_ameacas.md
│   ├── medidas_preventivas.md
│   ├── deteccao_e_mitigacao.md
│   └── conclusao.md
│
├── testes/
│   ├── __init__.py
│   ├── test_ransomware.py
│   └── test_keylogger.py
│
├── docs/
│   ├── arquitetura.md
│   └── instrucoes_de_execucao.md
│
├── evidencias/
│   └── .gitkeep
│
└── .venv/                    # ambiente virtual (nao commitado)
```

---

## ✅ Pré-requisitos

- Python 3.10+ (testado com Python 3.14.9).
- Acesso ao terminal (PowerShell, cmd ou Git Bash).
- Conexão com internet para instalar as dependências (uma única vez).

---

## 🚀 Instalação

No Windows, abra o terminal na pasta do projeto:

```powershell
cd C:\Users\Hawk\Documents\project-cyber
```

Crie e ative o ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

Instale as dependências:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Verifique a instalação:

```powershell
python -c "import cryptography; print('cryptography OK')"
python -c "import pytest; print('pytest OK')"
```

---

## 🔐 Como executar o ransomware simulado

Com o ambiente virtual ativado, na raiz do projeto:

```powershell
python ransomware/simulacao.py
```

Ou como módulo:

```powershell
python -m ransomware.simulacao
```

Fluxo do menu:

1. **Gerar arquivos de teste** — cria arquivos `.txt` em `ransomware/arquivos_teste/`.
2. **Gerar e salvar chave criptografica** — gera uma chave Fernet e a salva em `ransomware/chave.secret` (apenas local, nunca enviada pela internet).
3. **Criptografar arquivos de teste** — cifra os arquivos (renomeia com `.criptografado`).
4. **Descriptografar arquivos de teste** — restaura os arquivos ao estado original usando a chave local.
5. **Verificar integridade** — confirma que o conteúdo original foi recuperado.
6. **Listar arquivos de teste** — mostra o estado atual da pasta.
0. **Sair** — encerra o programa.

Todas as operacoes ficam restritas a `ransomware/arquivos_teste/`. Nenhum arquivo
fora do laboratorio e acessado ou modificado.

---

## ⌨️ Como executar o keylogger educacional

Com o ambiente virtual ativado, na raiz do projeto:

```powershell
python keylogger/simulacao.py
```

Fluxo:

1. Uma janela Tkinter se abre.
2. Clique em **"Autorizar e Iniciar"** e confirme a autorizacao.
3. Digite no campo de texto — somente o digitado aqui sera registrado.
4. Clique em **"Finalizar Captura"** para encerrar (registros sao impressos no terminal).
5. Clique em **"Visualizar Registros"** para ver o arquivo TXT (`keylogger/logs/registro.txt`).
6. Clique em **"Sair"** para fechar.

Nao ha captura global de teclado, execucao oculta, persistencia ou coleta de credenciais.

---

## 🧪 Como executar os testes

Com o ambiente virtual ativado:

```powershell
python -m pytest testes/ -v
```

Resultados esperados: todos os testes passando (29 testes: ransomware e keylogger).

---

## 📊 Resultados esperados

| Ação | Resultado esperado |
|------|-------------------|
| Gerar arquivos de teste | Arquivos `.txt` criados em `arquivos_teste/` |
| Gerar chave | Arquivo `chave.secret` criado localmente |
| Criptografar | Arquivos renomeados com `.criptografado`, conteudo ilegível |
| Descriptografar | Arquivos restaurados ao nome e conteudo original |
| Integridade | Conteudo recuperado idêntico ao original |
| Keylogger | Janela abre, texto registrado, `registro.txt` criado |
| Testes | Todos passando (29/29) |

---

## 🔒 Conceitos de segurança demonstrados

- Criptografia simetrica (Fernet) e seu uso em ransomware.
- Diferença entre criptografacao e descriptografacao.
- Keylogger e risco de captura de entradas.
- Engenharia social e phishing.
- Vulnerabilidades humanas.
- Antivirus, EDR, firewall e sandboxing.
- Atualizacoes de seguranca.
- Backup 3-2-1.
- Autenticacao multifator (MFA).
- Princípio do menor privilégio.
- Monitoramento de processos e deteccao de atividades suspeitas.
- Resposta a incidentes e recuperacao de arquivos.

Veja a pasta `defesa/` para a documentacao completa.

---

## 🛡️ Medidas de prevenção

- Ative a autenticacao multifator (MFA).
- Mantenha sistemas e aplicativos atualizados.
- Use backup 3-2-1 (3 copias, 2 meios, 1 fora do local).
- Aplique o princípio do menor privilégio.
- Nao clique em links suspeitos nem abra anexos de origem desconhecida.
- Use antivirus/EDR e firewall.
- Treine usuarios contra engenharia social e phishing.

Detalhes em `defesa/medidas_preventivas.md` e `defesa/deteccao_e_mitigacao.md`.

---

## ⚠️ Limitações do laboratório

- Funciona apenas dentro da pasta do projeto (`project-cyber/`).
- A chave criptografica e armazenada localmente; perda dela impede recuperacao.
- O keylogger registra apenas o digitado na propria janela de teste.
- Nao e uma ferramenta de ataque real; nao possui persistencia, ocultacao,
  evasao de AV ou exfiltracao.
- Interface grafica requer ambiente com display (Windows/macOS/Linux com X11).

---

## ⚖️ Aviso de uso exclusivamente educacional

Este projeto foi desenvolvido exclusivamente para fins educacionais e
academicos (Desafio DIO). Nao utilize os conceitos aqui demonstrados para
acessar, cifrar, capturar teclado ou danificar sistemas de terceiros sem
autorizacao expressa. O uso indevido de tecnicas de ciberseguranca pode ser
ilegal e eticamente inaceitavel.

---

## 🏁 Conclusão

O laboratorio entrega um conjunto funcional, testado e documentado que
demonstra os principais conceitos de ransomware, keylogger, criptografia e
defesa digital, com qualidade adequada para portifolio e entrega academica.

---

## 📚 Referências oficiais

- Python: https://www.python.org/
- cryptography (Fernet): https://cryptography.io/
- pytest: https://docs.pytest.org/
- Tkinter: https://docs.python.org/3/library/tkinter.html
- CISA - Ransomware: https://www.cisa.gov/ransomware
- CISA - Phishing: https://www.cisa.gov/phishing
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework

---

## 📄 Licença

Distribuído sob a licença MIT. Veja o arquivo `LICENSE`.
