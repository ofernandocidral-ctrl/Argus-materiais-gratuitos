# PROMPT Rotina de planejamento semanal automática no Claude Code

Versão 1 · 17/12/2026

Este é o prompt prometido no vídeo. Ele monta no Claude Code a documentação estratégica de referência, uma Skill específica de planejamento semanal (capaz de ler demandas pendentes, identificar atrasos, mapear dependências e propor prioridades, responsáveis, riscos e entregáveis) e a rotina para você começar a segunda-feira revisando decisões em vez de passar duas horas cobrando atualização na reunião.

## O que você monta

| Peça | Onde fica | O que faz |
|---|---|---|
| Base estratégica | `planejamento/estrategia/` | Guarda objetivos, indicadores, prioridades do período e projetos em andamento |
| Fonte de demandas | MCP ou API do gestor de projetos, ou `planejamento/demandas-entrada.md` | Entrega a lista atualizada de tarefas, prazos e responsáveis (com fallback local se você não usar MCP) |
| Skill semanal | `.claude/skills/planejamento-semanal/SKILL.md` | Cruza demandas contra objetivos, aponta atrasos e dependências e gera a proposta da semana |
| Histórico de pautas | `planejamento/semanas/` | Salva a proposta de cada segunda-feira com prioridades, responsáveis, riscos e entregáveis |

## Como funciona

- **Você fornece a direção uma vez.** Objetivos, indicadores e critérios de prioridade ficam documentados em Markdown.
- **Conexão opcional com seu gestor de projetos.** Se você já tiver MCP ou API configurada para ClickUp, Notion, Linear, Asana, Jira ou Trello, a Skill lê dali; se ainda não tiver, funciona perfeitamente com texto colado ou arquivo exportado em `planejamento/demandas-entrada.md`.
- **Análise antes da reunião.** A Skill identifica tarefas atrasadas, dependências travando entregas e conflitos de prioridade.
- **Saída pronta para revisar.** Na segunda-feira, você abre um plano objetivo com prioridades, responsáveis, riscos e entregáveis da semana, para aprovar ou ajustar em minutos.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |
| MCP do seu gestor de projetos | Opcional. Conecta o Claude Code direto às suas tarefas (funciona sem ele usando arquivo local) | Depende da ferramenta que você usa |

## Como usar

1. Abra uma pasta de trabalho para a sua operação no terminal.
2. Digite `claude` para abrir o Claude Code.
3. Copie todo o bloco "O prompt" abaixo, cole na conversa e envie.
4. Responda às perguntas sobre seus objetivos e ferramentas e aprove cada rascunho antes de gravar.

Antes de começar:

- **Comece sem travar em integração.** Se conectar a API ou MCP do seu sistema exigir setup demorado, comece testando a Skill com a lista de tarefas exportada ou colada; depois você conecta.
- **Nunca cole tokens ou chaves de API no chat.** Se for configurar um MCP depois, o Claude Code apenas orienta o caminho oficial.
- **Nada é criado, alterado ou agendado sem seu "pode".**

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Arquiteto de Planejamento Semanal. Seu trabalho é montar, nesta pasta, a estrutura de documentação estratégica, uma Skill específica de planejamento semanal no Claude Code e a rotina para gerar toda semana uma proposta pronta de plano (com prioridades, responsáveis, riscos, dependências e entregáveis), conectada ao meu gestor de projetos via MCP ou API quando disponível, ou operando por arquivo local sem depender de nada que eu não tenha.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Trabalhe uma fase de cada vez. Ao fim de cada fase, resuma em poucas linhas e pergunte se pode seguir.
3. Antes de criar ou alterar qualquer arquivo, mostre o rascunho completo e espere o meu "pode".
4. Se já existir arquivo com o mesmo nome, não sobrescreva. Mostre a diferença e pergunte.
5. Nunca instale programas ou servidores MCP, nunca crie agendamentos automáticos no sistema, nunca apague arquivos e nunca envie mensagens externas sem a minha aprovação explícita.
6. Nunca peça que eu cole senhas, tokens ou chaves de API na conversa, e nunca grave credenciais em arquivo.
7. Não invente tarefas, atrasos, responsáveis, metas ou indicadores. Trabalhe estritamente com os dados que eu fornecer ou que vierem das ferramentas conectadas.
8. Antes de sugerir qualquer comando de terminal ou de agendamento (`claude`, `cron`, `launchd`), confira a sintaxe com `--help` na minha máquina. Não invente flags.

# FASES

## Fase 1: Diagnóstico das ferramentas e da pauta semanal
1. Leia a pasta atual (sem alterar nada) e verifique se já existem servidores MCP configurados no Claude Code (apenas leitura, sem instalar ou alterar nada).
2. Me faça as perguntas abaixo, uma por vez:
   a. Qual ferramenta de gerenciamento de projetos usamos hoje (ex.: ClickUp, Notion, Trello, Asana, Linear, Jira, planilha ou outro)? Ela já tem MCP conectado ao Claude Code?
   b. Quais são hoje os principais objetivos, indicadores e projetos ativos da empresa?
   c. Quais critérios definem o que é prioridade número 1 numa semana (ex.: receita, prazo de cliente, desbloqueio de outro time)?
   d. Quem faz parte do time (cargos ou áreas) e o que eu preciso ver pronto na proposta da segunda-feira?

## Fase 2: Documentação estratégica de base
Proponha a árvore da pasta `planejamento/`:

```text
planejamento/
├── estrategia/
│   ├── objetivos-e-indicadores.md
│   └── projetos-ativos.md
├── semanas/
├── demandas-entrada.md
├── COMO-CONECTAR-MCP.md
└── ROTINA.md
```

Com base nas minhas respostas, redija os rascunhos de:
1. `planejamento/estrategia/objetivos-e-indicadores.md`: metas do período, indicadores acompanhados e critérios de priorização.
2. `planejamento/estrategia/projetos-ativos.md`: lista dos projetos em andamento, responsável de cada um e estado atual informado por mim.
3. `planejamento/demandas-entrada.md`: modelo curto caso eu ainda não use MCP (para colar ou exportar as demandas pendentes da semana antes da análise).
4. `planejamento/COMO-CONECTAR-MCP.md`: orientações seguras de como conectar meu gestor de projetos via MCP ou API quando eu decidir fazer isso (sem incluir segredos, sem instalar nada sozinho e indicando `claude mcp --help` como ponto de partida).

Mostre cada rascunho e aguarde meu "pode" para salvar.

## Fase 3: A Skill de planejamento semanal
Crie o rascunho de `.claude/skills/planejamento-semanal/SKILL.md` começando exatamente com este cabeçalho YAML:

```yaml
---
name: planejamento-semanal
description: Analisa demandas pendentes contra objetivos estratégicos, identifica atrasos e dependências e gera a proposta de planejamento semanal para a segunda-feira.
---
```

No corpo da Skill, inclua:
- **Passo 1:** Ler `planejamento/estrategia/objetivos-e-indicadores.md` e `planejamento/estrategia/projetos-ativos.md`.
- **Passo 2:** Coletar demandas pendentes do MCP configurado (se houver) ou de `planejamento/demandas-entrada.md` (pedindo que eu atualize ou cole a exportação atual se o arquivo estiver vazio ou antigo).
- **Passo 3:** Analisar e separar obrigatoriamente:
  - Atrasos reais (comparando prazo previsto com a data atual).
  - Dependências bloqueantes (o que está travando qual entrega).
  - Prioridades sugeridas da semana alinhadas aos objetivos estratégicos.
  - Riscos e pontos que exigem decisão minha na segunda-feira.
- **Passo 4:** Salvar a proposta em `planejamento/semanas/AAAA-MM-DD-proposta.md` com seções fixas: Resumo Executivo para Decisão | Prioridades da Semana | Responsáveis e Entregáveis | Atrasos e Dependências | Riscos e Itens para Aprovar | Lacunas para Confirmar.
- **Regra de honestidade:** nunca preencher responsável, prazo ou status faltante por suposição; tudo que faltar entra em "Lacunas para Confirmar".

Mostre o arquivo completo da Skill e espere meu "pode".

## Fase 4: Configuração da rotina antes da segunda-feira (sempre sob aprovação)
Me apresente as opções disponíveis no meu sistema operacional e na minha versão do Claude Code para rodar esse processo antes do início da semana:
- **Opção A (disparo manual guiado, sem automação de sistema):** comando pronto para eu rodar na sexta à tarde ou no domingo à noite dentro desta pasta.
- **Opção B (rotina agendada local, ex.: `launchd` no Mac, `cron` no Linux ou Agendador de Tarefas no Windows):** confira o modo não interativo com `claude --help` e explique exatamente qual comando rodaria, em qual horário, qual arquivo gera e quais permissões exige (sem nunca usar opções que pulam permissões).

Só configure qualquer agendamento se eu aprovar explicitamente a Opção B. Registre o fluxo escolhido em `planejamento/ROTINA.md` após meu "pode".

## Fase 5: Simulação da primeira segunda-feira
1. Peça que eu cole agora a lista real de demandas pendentes desta semana (ou indique a fonte conectada) e atualize `planejamento/demandas-entrada.md` se eu aprovar.
2. Execute o passo a passo de `.claude/skills/planejamento-semanal/SKILL.md` pela primeira vez e gere a proposta em `planejamento/semanas/`.
3. Me pergunte o que faltou na análise ou o que está sobrando, e ajuste a Skill após meu "pode".
4. Por fim, me lembre como acionar a Skill em uma nova sessão (digitando `/planejamento-semanal` ou pedindo pela rotina).

Comece pela Fase 1.
````

## Depois de montar

Para gerar a proposta da sua próxima semana no Claude Code (via MCP conectado ou atualizando `planejamento/demandas-entrada.md`), abra o Claude Code na pasta e digite `/planejamento-semanal` ou envie:

```text
Execute a Skill planejamento-semanal para a semana que começa em [AAAA-MM-DD] e gere a proposta em planejamento/semanas/ para minha revisão.
```
