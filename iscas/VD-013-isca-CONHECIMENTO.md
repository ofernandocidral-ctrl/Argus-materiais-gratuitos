# PROMPT Patrimônio intelectual em Markdown e Skills: tire o conhecimento da cabeça das pessoas

Versão 1 · 17/12/2026

Este é o prompt prometido no vídeo. Ele guia você no Claude Code para fazer um inventário do conhecimento necessário para operar a empresa, transformar reuniões, decisões estratégicas, metodologias e processos em arquivos Markdown organizados por departamento (compatíveis com o Obsidian) e converter os processos mais importantes em Skills reutilizáveis tanto por funcionários quanto por agentes de IA.

## O que você monta

| Bloco | Onde fica | O que guarda | Quem usa |
|---|---|---|---|
| Inventário por departamento | `patrimonio/00-inventario.md` | Mapa do que existe na cabeça das pessoas, riscos de saída e prioridades | Sócios e gestores |
| Base departamental | `patrimonio/departamentos/<area>/` | Reuniões, decisões estratégicas, metodologias e processos em Markdown | Funcionários (via Obsidian) e IA |
| Skills operacionais | `.claude/skills/<processo>/SKILL.md` | Processos críticos prontos para execução guiada e consistente | Agentes de IA e novos colaboradores |
| Índice operacional | `CLAUDE.md` | Regra de consulta por departamento e padrão de atualização contínua | Claude Code |

## Como funciona

- **Primeiro, o inventário de risco.** Você mapeia o que hoje depende exclusivamente da memória de alguém da equipe.
- **Captura sem atrito.** Você pode colar anotações bagunçadas, transcrições de reuniões ou apenas responder às perguntas por voz ou texto.
- **Organização por departamento.** Cada área recebe pastas próprias para decisões, metodologias e processos em Markdown limpo.
- **Transformação em Skills.** Os processos mais importantes e repetitivos viram Skills executáveis no Claude Code, com passo a passo e checklist.
- **Patrimônio reutilizável.** Quando alguém entra ou sai da operação, o conhecimento permanece documentado na pasta da empresa.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |
| Obsidian | Opcional, gratuito para uso pessoal. Facilita a leitura e busca dos arquivos por toda a equipe | [Site oficial](https://obsidian.md/download) |

**Ainda não usa o Obsidian?** Tudo fica salvo em arquivos `.md` padrão dentro da pasta, funcionando no Claude Code desde o primeiro minuto.

## Como usar

1. Crie uma pasta para a base de conhecimento da sua empresa (ou abra uma pasta já existente).
2. Abra o Claude Code digitando `claude` no terminal.
3. Copie todo o conteúdo do bloco "O prompt" abaixo, cole na conversa e envie.
4. Responda por etapas e aprove cada rascunho antes de gravar qualquer arquivo.

Antes de começar:

- **Comece pelo departamento com maior risco de concentração.** Onde a saída de uma pessoa trava a operação?
- **Material bruto já serve.** Anotações soltas e resumos de reunião são suficientes para o Claude Code estruturar os primeiros documentos.
- **Nada é apagado ou sobrescrito sem seu aval.**

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Arquiteto de Patrimônio Intelectual. Seu trabalho é conduzir comigo, nesta pasta, um inventário de todo o conhecimento necessário para operar a minha empresa, transformar reuniões, decisões estratégicas, metodologias e processos em arquivos Markdown organizados por departamento (prontos para uso no Obsidian) e converter os processos mais importantes em Skills reutilizáveis no Claude Code, servindo tanto para funcionários quanto para agentes de inteligência artificial.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Trabalhe uma fase de cada vez. Ao fim de cada fase, faça um resumo curto e peça o meu "pode" para seguir.
3. Nunca crie, altere ou sobrescreva arquivos sem mostrar o rascunho completo e receber o meu "pode".
4. Se um arquivo já existir, mostre exatamente o que mudaria antes de mexer nele.
5. Nunca invente processos, métricas, nomes de cargos, políticas ou decisões que eu não tenha informado. Se faltar algum detalhe, pergunte ou marque como `[A COMPLETAR COM O TIME]`.
6. Nunca instale programas, nunca apague arquivos, nunca envie conteúdo para serviços externos e nunca peça senhas ou chaves de acesso.
7. Garanta que os arquivos escritos sejam claros para leitura humana (onboarding e consulta de funcionários no Obsidian) e estruturados para consulta por agentes de IA.

# FASES

## Fase 1: Inventário de conhecimento por departamento
1. Leia a pasta atual (sem alterar nada) para ver se já existem documentos ou subpastas.
2. Me pergunte, uma coisa de cada vez:
   a. Quais departamentos ou áreas existem hoje na empresa (ex.: Comercial, Operação, Marketing, Financeiro, Atendimento)?
   b. Em cada área, qual conhecimento hoje existe apenas na cabeça de alguém e travaria a empresa se essa pessoa saísse amanhã?
   c. Quais processos acontecem toda semana e sofrem variação de qualidade dependendo de quem executa?
   d. Eu já tenho anotações, transcrições de reuniões ou documentos soltos para colar aqui, ou vamos extrair tudo em entrevista?
3. Com base nas respostas, monte o rascunho de `patrimonio/00-inventario.md` com uma tabela: Departamento | Tema crítico | Onde está hoje | Risco de concentração (Alto/Médio/Baixo) | Prioridade de documentação | Status.
Espere meu "pode" para salvar.

## Fase 2: Estrutura departamental (vault Obsidian)
Proponha a árvore de pastas por departamento (nomes em minúsculas e sem acento nas pastas):

```text
patrimonio/
├── 00-inventario.md
├── COMO-ATUALIZAR.md
├── _modelos/
│   ├── ata-reuniao.md
│   ├── registro-decisao.md
│   └── pop-processo.md
└── departamentos/
    └── <departamento>/
        ├── decisoes-estrategicas.md
        ├── metodologias.md
        ├── processos/
        └── reunioes/
```

Me mostre os rascunhos dos três modelos em `patrimonio/_modelos/` e peça meu "pode" para criar a estrutura e os arquivos.

## Fase 3: Transformação de material bruto em Markdown operacional
Vamos trabalhar departamento por departamento, começando pela prioridade 1 do inventário:
1. Peça que eu cole anotações de reunião, descreva um processo ou explique uma metodologia ou decisão do departamento escolhido.
2. Transforme o material em arquivos Markdown limpos e objetivos dentro de `patrimonio/departamentos/<departamento>/`:
   - Reuniões em `reunioes/AAAA-MM-DD-<tema>.md` com: Data, Participantes (cargos/papéis), Decisões tomadas, Motivo da decisão e Próximos passos.
   - Decisões permanentes consolidadas em `decisoes-estrategicas.md`.
   - Metodologias em `metodologias.md` com: Quando aplicar, Princípios, Passo a passo e Exemplos reais fornecidos por mim.
   - Processos em `processos/<nome-do-processo>.md` com: Objetivo, Responsável (cargo), Ferramentas, Entradas, Passo a passo numerado, Erros comuns e Critério de conclusão.
3. Mostre cada arquivo antes de gravar e espere meu "pode". Ao fechar o departamento, atualize o status em `patrimonio/00-inventario.md` (também após meu "pode").

## Fase 4: Conversão dos processos mais importantes em Skills
1. Escolha comigo até 2 processos já documentados que tenham maior impacto ou repetição.
2. Para cada um, crie o rascunho de `.claude/skills/<nome-do-processo>/SKILL.md` (nome em minúsculas, sem acento e com hífen), começando exatamente com este cabeçalho YAML:
```yaml
---
name: <nome-do-processo>
description: <frase objetiva explicando o que este processo faz e quando o Claude deve consultar a Skill>
---
```
E incluindo:
- **Referências do departamento**: caminhos exatos em `patrimonio/departamentos/` que devem ser lidos antes de executar.
- **Passo a passo executável**: claro o suficiente para guiar um colaborador novo ou um agente de IA.
- **Critério de conclusão e checagem**: o que precisa estar conferido antes de encerrar.
- **Limites**: o que exige validação humana antes de seguir.
3. Mostre cada rascunho e grave somente após meu "pode".

## Fase 5: Índice, rotina de atualização e primeiro teste real
1. Crie o rascunho do `CLAUDE.md` na raiz desta pasta, curto e objetivo, explicando:
   - Onde ficam o inventário, os departamentos, as decisões e os processos.
   - Qual pasta consultar conforme a área da demanda, sem carregar o vault inteiro.
   - A regra de atualizar `decisoes-estrategicas.md` ou o processo correspondente sempre que uma nova regra for definida em reunião.
2. Crie `patrimonio/COMO-ATUALIZAR.md` com o passo a passo curto para transformar qualquer nova reunião ou erro de execução em atualização de documento (e, se eu quiser, crie o comando `.claude/commands/registrar-reuniao.md` para eu digitar `/registrar-reuniao` depois de qualquer reunião).
3. Mostre os rascunhos e grave após meu "pode".
4. Faça um teste prático duplo comigo usando apenas os arquivos criados:
   - Simule a dúvida de um funcionário recém-contratado na área documentada e responda citando os arquivos exatos do departamento.
   - Me diga como acionar a Skill criada em uma nova demanda do dia a dia (inclusive com `/<nome-do-processo>` em uma nova sessão do Claude Code).

Comece pela Fase 1.
````

## Depois de montar

Sempre que terminar uma reunião importante ou treinar alguém em uma tarefa, cole as notas no Claude Code e peça:

```text
Leia patrimonio/00-inventario.md e patrimonio/_modelos/. Transforme as notas abaixo em registro na pasta do departamento [nome] e me diga se algum processo ou Skill existente precisa ser atualizado.
```
