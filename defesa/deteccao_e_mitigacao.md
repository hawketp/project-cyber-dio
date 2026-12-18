# Detecção e Mitigação

Como identificar e conter ataques de ransomware e keylogger antes que causem
danos irreversiveis.

## 1. Sinais de Ataque por Ransomware

- Varios arquivos renomeados rapidamente com extensao estranha
  (ex.: .criptografado, .locked, .crypt).
- Arquivos que nao abrem mais ou exibem conteudo ilegivel.
- Aparecimento de mensagens de resgate (notas de resgate) em pastas.
- Uso anormalmente alto de CPU e disco por processo desconhecido.
- Alteracao em massa de data/hora de modificacao de arquivos.

## 2. Sinais de Keylogger

- Lentidao inexplicavel do sistema ou atraso ao digitar.
- Processos desconhecidos em execucao no gerenciador de tarefas.
- Contas acessadas de locais estranhos ou tentativas de login falhas
  seguidas de sucesso (credenciais possivelmente capturadas).
- Presenca de hardware desconhecido entre teclado e computador (keylogger
  fisico).

## 3. Tecnicas de Detecção

- **Monitoramento de processos**: observar processos iniciando criptografia
  de arquivos ou acessando grandes volumes de dados.
- **Analise de comportamento**: EDR detecta padroes como cifragem em massa
  e tentativas de desativar seguranca.
- **Logs do sistema**: revisar logs de autenticacao, execucao de processos e
  conexoes de rede.
- **Sandbox**: analisar arquivos suspeitos em ambiente isolado antes de
  executa-los na producao.
- **Detecção baseada em assinatura**: antivirus identifica malware conhecido.
- **Detecção baseada em comportamento**: identifica padroes anormais mesmo
  sem assinatura conhecida.

## 4. Mitigacao imediata (contencao)

Ao suspeitar de ransomware ou keylogger:

1. **Isolamento**: desconecte o dispositivo da rede (Wi-Fi e cabo de rede)
   para impedir propagacao e exfiltracao.
2. **Não pague resgate**: pagamento nao garante recuperacao e financia
   criminosos.
3. **Desligue o equipamento afetado** apenas se nao for possivel isolar de
   outra forma (para evitar cifra de mais arquivos), mas lembre que o
   desligamento pode perder evidencias na memoria RAM.
4. **Identifique o paciente zero**: descubra qual maquina ou usuario iniciou
   o ataque.
5. **Avalie o escopo**: determine quais arquivos e sistemas foram afetados.

## 5. Eradicacao e Recuperação

- Remova o malware com antivirus/EDR ou reinstale o sistema do zero.
- Restaure arquivos a partir de backups limpos e nao comprometidos
  (estrategia 3-2-1).
- Verifique a integridade dos arquivos restaurados antes de reconectar à rede.
- Atualize todas as senhas de contas acessadas no dispositivo afetado.

## 6. Pos-Incidente

- Conduza uma analise pos-incidente (liçoes aprendidas).
- Corrija a vulnerabilidade que permitiu o ataque (phishing, software
  desatualizado, permissao excessiva).
- Reforce treinamento de usuarios e políticas de seguranca.
- Atualize o plano de resposta a incidentes com base no ocorrido.

## 7. Resposta a Incidentes - fases resumidas

1. **Preparacao**: equipe, ferramentas, planos e backups prontos.
2. **Deteccao e analise**: confirmar o incidente e avaliar impacto.
3. **Contencao**: isolar sistemas afetados para limitar danos.
4. **Eradicacao**: remover a ameaça do ambiente.
5. **Recuperacao**: restaurar servicos e dados a partir de backups.
6. **Analise pos-incidente**: documentar o ocorrido e melhorar defesas.

## Conclusão da mitigacao

A deteccao precoce e a resposta rápida reduzem drasticamente o impacto de
ransomware e keyloggers. Backups testados e isolados sao a ultima linha de
defesa e garantem recuperacao sem pagamento de resgate.
