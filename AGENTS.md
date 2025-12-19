# AGENTS.md — EcoFlex

## Regras dos agentes (obrigatório)
- Consulte antes de trabalhar: leia este arquivo e confirme o objetivo.
- Siga sempre: ANALISE → PLANEJE → DESENVOLVA → TESTE → REVISE → DOCUMENTE.
- Marque concluído ([x]) apenas quando validado (rodou e conferiu).
- Adicione novas ações conforme surgirem (linguagem simples e objetiva).

## Objetivo do app (Brasil)
App para ajudar brasileiros a economizar com gastos de combustível (Gasolina x Álcool).
Requisitos:
- Uma única tela.
- Campos: distância (km), consumo gasolina (km/l), consumo álcool (km/l), preço gasolina (R$), preço álcool (R$).
- Botão: “Calcular”.
- Resultado: custo gasolina, custo álcool, combustível mais vantajoso e economia em R$ (2 casas).
- Validação: obrigatórios, numéricos e positivos; mensagens curtas.
- Sem backend, sem banco, sem histórico, sem login.
- Monetização: AdMob (banner adaptativo + interstitial baixa frequência após X cálculos).
- Política de privacidade + aviso de anúncios (tela simples/modal ou rodapé).

## Checklist de execução (marcar só quando validado)
- [ ] ANALISE: requisitos confirmados e riscos anotados
- [ ] PLANEJE: tarefas quebradas em passos pequenos
- [ ] DESENVOLVA: alterações em pequenos commits
- [ ] TESTE: rodar app + rodar testes unitários
- [ ] REVISE: revisar legibilidade, edge cases, UX e segurança
- [ ] DOCUMENTE: atualizar README/CHANGELOG

## Padrão Git
- Commits: Conventional Commits (feat/fix/docs/test/chore)
- Versionamento: SemVer (vX.Y.Z)
