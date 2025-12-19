# STATUS - EcoFlex (Worklog e Plano Vivo)

Este arquivo e a fonte de verdade para o andamento do projeto. Ele deve ser lido
antes de qualquer atividade e atualizado ao final de cada sessao de trabalho.
Nao apagar historico; sempre acrescentar novas acoes e registros.

## Regras obrigatorias (IA e humanos)
- Ler este arquivo e AGENTS.md antes de agir.
- Seguir sempre: ANALISE -> PLANEJE -> DESENVOLVA -> TESTE -> REVISE -> DOCUMENTE.
- Marcar concluido ([x]) somente quando validado (rodou e conferiu).
- Registrar toda nova acao, situacao, risco, decisao e proximo passo.
- Atualizar este arquivo ao final de cada sessao, mesmo que nada tenha mudado.
- Datas e horarios devem ser inseridos automaticamente pela IA no momento do registro.

## Objetivo atual (resumo curto)
- App mobile (1 tela) para calcular custo Gasolina x Alcool com economia.
- Sem backend, sem login, sem historico.
- Monetizacao por anuncios (AdMob via flet-ads).
- Politica de privacidade e aviso de anuncios dentro do app.

## Checklist do fluxo (status atual)
- [ ] ANALISE: requisitos confirmados e riscos anotados
- [ ] PLANEJE: tarefas quebradas em passos pequenos
- [ ] DESENVOLVA: alteracoes em pequenos commits
- [ ] TESTE: rodar app + rodar testes unitarios
- [ ] REVISE: revisar legibilidade, edge cases, UX e seguranca
- [ ] DOCUMENTE: atualizar README/CHANGELOG

## Acoes em andamento (backlog operacional)
| ID | Acao | Motivo | Status | Responsavel | Criado em (auto) | Atualizado em (auto) |
|----|------|--------|--------|-------------|-----------|---------------|
| 1 | Revisar requisitos e gaps do sistema atual | Confirmar escopo | concluido | IA | 2025-12-18 22:43 -04:00 | 2025-12-18 22:43 -04:00 |
| 2 | Definir estrategia de anuncios (banner + interstitial) | Monetizacao automatica | concluido | IA | 2025-12-18 22:43 -04:00 | 2025-12-18 22:43 -04:00 |
| 3 | Especificar politica de privacidade e aviso de anuncios | Compliance | concluido | IA | 2025-12-18 22:43 -04:00 | 2025-12-18 22:43 -04:00 |
| 4 | Planejar UX mobile (layout responsivo) | Usabilidade | concluido | IA | 2025-12-18 22:43 -04:00 | 2025-12-18 22:43 -04:00 |
| 5 | Criar arquivo STATUS.md para registro continuo | Controle de sequencia | concluido | IA | 2025-12-18 22:43 -04:00 | 2025-12-18 22:43 -04:00 |
| 6 | Ajustar STATUS.md para datas automaticas | Requisito do usuario | concluido | IA | 2025-12-18 22:43 -04:00 | 2025-12-18 22:43 -04:00 |

## Situacoes, riscos e bloqueios
- (2025-12-18 23:05 -04:00) CLI do flet nao estava no PATH; iniciar com `.\.venv\Scripts\python.exe -m flet`.
- (2025-12-18 23:14 -04:00) `main.py` tinha aspas escapadas (`\"`) causando SyntaxError; reescrevi o arquivo com sintaxe valida.

## Decisoes tomadas
- (AUTO) Nenhuma registrada.

## Registro de sessao (worklog)
Use um bloco por sessao. Sempre adicionar no topo. A data/hora deve ser registrada automaticamente.

### 2025-12-18 23:14 -04:00
- Contexto: corrigir SyntaxError ao executar o app.
- Acoes feitas: reescrevi `main.py` removendo aspas escapadas e mantendo strings corretas.
- Comandos/testes: `Get-Date -Format "yyyy-MM-dd HH:mm K"`.
- Validacoes: nao rodei o app nesta sessao.
- Pendencias: executar `.\.venv\Scripts\flet.exe run main.py` para confirmar abertura da janela.

### 2025-12-18 23:05 -04:00
- Contexto: iniciar o app localmente por solicitacao do usuario.
- Acoes feitas: tentei iniciar via `flet run main.py`; como `flet` nao estava no PATH, iniciei via `.\.venv\Scripts\python.exe -m flet run main.py`.
- Comandos/testes: `Start-Process -FilePath "flet" -ArgumentList "run","main.py"` (falhou), `Start-Process -FilePath ".\.venv\Scripts\python.exe" -ArgumentList "-m","flet","run","main.py"`.
- Validacoes: processo iniciado via venv; sem confirmacao de janela nesta sessao.
- Pendencias: se a UI nao abrir, rodar manualmente com venv ativada.

### 2025-12-18 22:43 -04:00
- Contexto: atualizar backlog com acoes discutidas na conversa.
- Acoes feitas: preenchi o backlog com status e datas automaticas (IDs 1-6).
- Comandos/testes: `Get-Date -Format "yyyy-MM-dd HH:mm K"`.
- Validacoes: conferi o conteudo atualizado do `STATUS.md`.
- Pendencias: nenhuma registrada.

### 2025-12-18 22:41 -04:00
- Contexto: ajustar o arquivo de status para registrar datas automaticamente e manter sequencia.
- Acoes feitas: atualizei `STATUS.md` com regras de data/horario automatico e marcadores "(auto)".
- Comandos/testes: `Get-Date -Format "yyyy-MM-dd HH:mm K"`.
- Validacoes: conferi o conteudo atualizado do `STATUS.md`.
- Pendencias: nenhuma registrada.

### AUTO (YYYY-MM-DD HH:MM TZ)
- Contexto: descrever rapidamente o objetivo da sessao.
- Acoes feitas: listar o que foi feito (com arquivos tocados).
- Comandos/testes: listar comandos e resultados (se houver).
- Validacoes: o que foi conferido/validado.
- Pendencias: o que ficou aberto.

## Retomar o trabalho (checklist rapido)
- Ler AGENTS.md e este STATUS.md.
- Verificar backlog operacional e situacoes/risco.
- Atualizar o status do checklist do fluxo.
- Definir 1-3 proximas acoes e registrar acima.
