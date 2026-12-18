# Analise de Ameaças Digitais

## 1. Ransomware

O ransomware é um tipo de software malicioso que bloqueia o acesso do
usuario a seus arquivos ou sistemas, geralmente por meio de criptografia,
e exige um pagamento (resgate, normalmente em criptomoedas) para restaurar
o acesso. 

Tipos comuns:
- **Crypto-ransomware**: criptografa arquivos e pede chave para descriptografar.
- **Locker-ransomware**: bloqueia o uso do sistema sem necessariamente cifrar arquivos.

Ciclo de ataque típico: entrega (phishing, anexo malicioso, exploit) ->
execução -> cifragem de arquivos -> exibição da mensagem de resgate.

## 2. Keylogger

Um keylogger registra as teclas pressionadas no teclado de um dispositivo.
Pode ser software (programa instalado) ou hardware (dispositivo fisico entre
o teclado e o computador). Captura tudo digitado: senhas, mensagens,
numeros de cartao, entre outros.

## 3. Engenharia Social

Tecnica que manipula pessoas para quebrar procedimentos de seguranca, em vez
de atacar vulnerabilidades tecnicas. Explora confianca, medo, urgencia e
curiosidade. Exemplo: ligar se passando por suporte de TI pedindo senha.

## 4. Phishing

Variante de engenharia social realizada por e-mail, mensagem (SMiShing) ou
telefone (vishing). O atacante se passa por uma entidade confiavel (banco,
empresa, serviço) para induzir a vitima a clicar em links maliciosos,
baixar anexos ou informar credenciais em sites falsos.

## 5. Vulnerabilidades Humanas

- Falta de consciencia de seguranca.
- Reutilizacao de senhas fracas.
- Clique impulsivo em links suspeitos.
- Descuidado com anexos de origem desconhecida.
- Falta de verificacao da identidade de quem solicita informacoes.

## 6. Antivirus e EDR

- **Antivirus**: detecta e remove malware conhecido por assinaturas e
  comportamento heuristico.
- **EDR (Endpoint Detection and Response)**: monitora endpoints em tempo
  real, detecta comportamento suspeito, permite resposta e investigacao de
  incidentes.

## 7. Firewall

Barreira de rede que controla o trafego de entrada e saida com base em
regras de seguranca, bloqueando acessos indevidos e limitando a exposicao
de servicos internos.

## 8. Sandboxing

Executa arquivos ou programas em um ambiente isolado para observar o
comportamento sem risco ao sistema principal. Util para analise de malware.

## 9. Atualizacoes de Seguranca

Corrigem vulnerabilidades conhecidas em sistemas operacionais,
aplicativos e firmware. Manter tudo atualizado reduz a superfície de ataque.

## 10. Backup 3-2-1

Estrategia de backup:
- **3** copias dos dados.
- **2** meios diferentes (ex.: disco local e nuvem).
- **1** copia fora do local (offsite), idealmente imutavel ou offline,
  para proteger contra ransomware que cifra backups conectados.

## 11. Autenticacao Multifator (MFA)

Exige mais de um fator de verificacao (algo que voce sabe - senha; algo que
voce tem - token/celular; algo que voce e - biometria). Dificulta muito o
acesso mesmo se a senha for roubada.

## 12. Princípio do Menor Privilégio

Usuario e processos recebem apenas as permissoes minima necessarias para
exercer suas funcoes, limitando o impacto de um eventual comprometimento.

## 13. Monitoramento de Processos

Acompanha processos em execucao para detectar comportamento anomalo
(criptografia em massa, acesso a muitos arquivos, conexoes de rede
inesperadas), caracteristico de ransomware e keyloggers.

## 14. Detecção de Atividades Suspeitas

Sinais de alerta:
- Arquivos renomeados em massa com extensao estranha.
- Uso elevado de CPU/disco por processo desconhecido.
- Conexoes de rede para ips/desconhecidos.
- Tentativas repetidas de acesso a arquivos sensiveis.

## 15. Resposta a Incidentes

Plano estruturado com fases: preparacao, deteccao, analise,
contencao, erradicacao, recuperacao e analise pos-incidente (liçoes
aprendidas).

## 16. Recuperação de Arquivos

Restaura dados a partir de backups após um ataque. A recuperacao so e
possível se existirem backups recentes e nao comprometidos, reforçando a
importancia da estrategia 3-2-1 e de backups offline/imutaveis.

## Conclusão

Nenhuma solução unica protege contra todas as ameaças. A seguranca efetiva
combina tecnologia (antivirus, EDR, firewall, backup), boas praticas
(MFA, menor privilégio, atualizacoes) e educacao continuada dos usuarios
contra engenharia social e phishing.
