# Arquitetura do Laboratorio de Ciberseguranca

## Visao geral

Projeto academico de ciberseguranca (Desafio DIO) desenvolvido em Python,
com dois simuladores educacionais:

- **Ransomware simulado**: cifragem/decifragem de arquivos com Fernet.
- **Keylogger educacional**: captura restrita a janela de teste local.

Todas as operacoes estao confinadas ao diretorio do laboratorio, sem
acesso a arquivos externos, sem transmissao de dados pela internet e sem
funcionalidades de malware operacional.

## Componentes

### Ransomware (`ransomware/`)

| Modulo | Responsabilidade |
|--------|------------------|
| `seguranca.py` | Protecao de diretorio; define raiz do lab, pasta de testes, caminho da chave e validacao de caminhos. |
| `gerar_arquivos_teste.py` | Gera arquivos .txt ficticios em `arquivos_teste/`. |
| `criptografia.py` | Gera/salva/carrega chave Fernet; cifra arquivos (ignora ja cifrados). |
| `descriptografia.py` | Decifra arquivos `.criptografado`, restaura nomes e conteudo original, verifica integridade. |
| `simulacao.py` | Menu de terminal com fluxo guiado. |
| `mensagem_resgate.txt` | Mensagem fictícia de resgate (educacional). |
| `arquivos_teste/` | Pasta onde ficam os arquivos de teste (unico local de escrita/leitura de dados). |

### Keylogger (`keylogger/`)

| Modulo | Responsabilidade |
|--------|------------------|
| `registro.py` | Escreve/le/limpa registros em `keylogger/logs/registro.txt`. |
| `simulacao.py` | Janela Tkinter com campo de texto, botoes iniciar/finalizar/visualizar e status. |

### Testes (`testes/`)

- `test_ransomware.py`: cobertura de geracao, chave, cifragem, decifragem, integridade, arquivo inexistente, protecao de diretorio, tratamento de erros.
- `test_keylogger.py`: cobertura de inicializacao, registro, criacao/leitura do TXT, encerramento e excecoes.

### Defesa (`defesa/`) e Docs (`docs/`)

Documentacao tecnica em portugues brasileiro sobre analise de ameaças,
medidas preventivas, deteccao/mitigacao, conclusao, arquitetura e instrucoes
de execucao.

## Protecao de diretorio (controle de acesso)

Todo acesso a arquivos passa por `validar_caminho()`, que resolve o caminho
e verifica se esta dentro de `project-cyber/` (raiz do laboratorio).
Caminhos fora do escopo geram `ValueError` e sao rejeitados antes de qualquer
leitura ou escrita. Isso impede acesso a arquivos pessoais, do sistema ou
fora do laboratorio.

## Fluxo de dados

1. Usuario gera arquivos de teste (`gerar_arquivos_teste`).
2. Usuario gera/salva chave Fernet localmente (`chave.secret`).
3. Arquivos sao cifrados e renomeados com extensão `.criptografado`; o
   original e removido apos escrita bem-sucedida do cifrado.
4. Usuario descriptografa; o conteudo original e restaurado e o arquivo
   cifrado removido.
5. Integridade e verificada comparando conteudo antes/depois.

## Tecnologias

- Python 3.14
- cryptography (Fernet)
- tkinter (interface do keylogger)
- pytest (testes automatizados)

## Segurança

- Nenhuma chave e transmitida pela internet.
- Nenhum dado capturado e enviado externamente.
- Nenhuma captura global de teclado, persistencia, ocultacao ou evasao de AV.
- Uso exclusivamente educacional.
