# FAST REPORT (FR)

Relatório curto para o usuário bater o olho e saber como está tudo. Ele pede com "FR".

## Formato

```
**FAST REPORT · 16h20**

| St | Tarefa | Ferramenta · modelo · esforço | Andamento | Agora | ETA |
|---|---|---|---|---|---|
| 🟢 | Página de vendas | Claude Code · Sonnet · alto | ███████░░░ 70% | montando a seção de preços | ~16h50 |
| ⏸️ | E-mails | Claude Code · Haiku · padrão | ░░░░░░░░░░ 0% | espera a página | ? |

**Esperando você:** aprovar o título em orquestracao/entregas/T01.md
```

- **St:** 🟢 rodando, ⏳ esperando, ⏸️ pausada, 🔴 erro ou travada.
- As linhas são exatamente as de `ativos.md`.
- Ferramenta, modelo e esforço aparecem em toda linha. Eles vêm de `ativos.md`, preenchidos na abertura do terminal e corrigidos a cada troca.
- Tarefa concluída aparece uma vez em "Pronto:" e sai da tabela.
- **ETA** com "~" quando for estimativa e "?" quando não houver base.
- "Esperando você" só traz o que depende mesmo do usuário, com o arquivo a abrir.

## De onde vem a porcentagem

De arquivo salvo, contagem de itens ou fala recente do agente. Combine a régua no começo, por exemplo: plano 15%, rascunho 50%, revisão 80%, entregue 100%. Para lotes, conte: "12 de 40 arquivos". Se o número cair, explique em uma frase.

## Um terminal só para o relatório

Com muitos agentes, um modelo leve pode montar o FR em um terminal ao lado:

1. Ele lê `ativos.md` e as telas, e só escreve o relatório.
2. Ele não fala com os outros agentes e não altera arquivos.
3. Só o orquestrador edita `ativos.md`.

Assim o orquestrador fica livre para coordenar.
