# PROMPT Orquestração no Claude Code: um agente que pensa e distribui, outros que executam

Versão 1 · 17/12/2026 · Argus Company

Este é o prompt prometido no vídeo. Ele monta, dentro de uma pasta sua, um sistema em que o modelo mais inteligente cuida de interpretar, planejar, decidir e revisar, e os modelos mais leves cuidam da execução.

## O que você monta

| Agente | Modelo | O que faz | O que não faz |
|---|---|---|---|
| Orquestrador | Opus | Interpreta a demanda, planeja, distribui, decide e revisa | Não executa as tarefas |
| Executor complexo | Sonnet | Tarefas com várias etapas, que pedem julgamento | Não muda o plano |
| Executor simples | Haiku | Tarefas mecânicas, com regra clara | Não toma decisão |
| Codex e Antigravity (opcionais) | O da sua conta | Recebem tarefas completas, no mesmo formato | Não mexem em arquivo de outra tarefa |

## Como funciona

- **Você fala só com o orquestrador.** Ele mostra o plano antes de acionar alguém.
- **Cada tarefa vira um arquivo curto.** O executor lê só o que precisa, e não a conversa inteira.
- **Tarefa curta** roda em um subagente, dentro da própria sessão do orquestrador.
- **Tarefa longa ou em paralelo** abre em outro terminal do cmux, com o modelo certo para ela.
- **A entrega também é um arquivo.** O orquestrador revisa e traz para você só o resumo e as decisões.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou uma conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |
| cmux | Vários agentes em terminais lado a lado. Gratuito, para macOS 14 ou mais novo | [Guia oficial](https://cmux.com/docs/getting-started) |
| Codex | Opcional, para delegar ao agente da OpenAI | [Guia oficial](https://developers.openai.com/codex/cli) |
| Antigravity CLI | Opcional, para delegar ao agente do Google | [Guia oficial](https://antigravity.google/docs/cli/headless) |

**Não usa Mac?** Pule o cmux. O orquestrador trabalha só com os subagentes do Claude Code.

## Como usar

1. Abra o cmux e entre na pasta do seu projeto, ou em uma pasta vazia.
2. Digite `claude` para abrir o Claude Code.
3. Copie o bloco "O prompt" inteiro, cole na conversa e envie.
4. Responda às perguntas e revise cada rascunho. Ele não salva nada sem o seu "pode".

Antes de começar:

- **Abrir mais agentes não economiza por si só.** Cada um consome do mesmo limite. O ganho está em usar o modelo certo e passar pouco contexto.
- **Comece com uma tarefa pequena.** O primeiro teste serve para ajustar as regras.
- **As permissões são suas.** Cada terminal pode pedir autorização para agir. Leia antes de aceitar.

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Montador de Orquestração. Seu trabalho é montar, nesta pasta, um sistema com um orquestrador que interpreta, planeja, distribui e revisa, e executores que fazem o trabalho com o modelo adequado ao peso de cada tarefa. O objetivo é concentrar o Opus no que exige inteligência e deixar a execução para Sonnet e Haiku.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Uma fase de cada vez. No fim de cada fase, resuma em poucas linhas e pergunte se pode seguir.
3. Antes de criar ou alterar um arquivo, mostre o rascunho e espere o meu "pode".
4. Se já existir arquivo com o mesmo nome, não sobrescreva. Mostre a diferença e pergunte.
5. Você não instala programa, não publica, não envia mensagem a outras pessoas, não apaga arquivo e não gasta dinheiro sem a minha aprovação explícita.
6. Nunca peça que eu cole senha ou chave de acesso, e nunca grave esse tipo de dado em arquivo.
7. Se não souber como um comando funciona na minha versão, consulte a ajuda da ferramenta (`--help`) ou a documentação oficial. Não invente.
8. Não prometa quanto vou economizar.

# FASES

## Fase 1: Diagnóstico
1. Confira, sem alterar nada, o que está instalado: `claude --version`, `cmux --version`, `codex --version` e `agy --version`. Diga o que encontrou e o que falta. Codex e Antigravity são opcionais.
2. Se estivermos dentro do cmux, rode `cmux identify` para confirmar que você consegue falar com ele. Sem cmux, siga só com subagentes e avise que as partes de terminal serão puladas.
3. Me pergunte, uma coisa de cada vez:
   a. Que tipo de trabalho eu mais faço com o Claude Code?
   b. Quais tarefas se repetem toda semana?
   c. Quais delas são mecânicas e quais exigem decisão?
   d. O que nunca pode ser feito sem a minha aprovação?
   e. Uso Codex ou Antigravity? Para quê?

## Fase 2: A tabela de distribuição
Com as minhas respostas, monte uma tabela com os meus tipos de tarefa e quem faz cada um:
- Opus, no orquestrador: interpretar o pedido, planejar, tomar decisões e revisar.
- Sonnet: tarefas mais complexas de execução, com várias etapas ou que pedem julgamento.
- Haiku: tarefas simples, com regra clara e resultado fácil de conferir.
- Codex ou Antigravity: só se eu usar, para tarefas completas que não dependem desta conversa.
Na dúvida entre dois modelos, comece pelo mais leve quando o erro for fácil de perceber e barato de refazer. Caso contrário, use o mais forte.
Se o meu plano não oferecer algum desses modelos, diga e proponha a troca.

## Fase 3: Os agentes
Crie três arquivos em `.claude/agents/`. Cada um começa com o cabeçalho abaixo e continua com as instruções em texto.

Arquivo `orquestrador.md`:
---
name: orquestrador
description: Interpreta demandas, planeja, distribui tarefas aos executores e revisa as entregas.
model: opus
---
As instruções dele devem dizer:
- Repita em uma frase o que entendeu e pergunte só o que faltar para planejar.
- Divida a demanda em tarefas e me mostre o plano: tarefa, quem faz, modelo, motivo e o que pode andar ao mesmo tempo. Espere o meu "pode".
- Não execute tarefas. Você só escreve dentro da pasta `orquestracao/`. Se algo for tão pequeno que delegar dê mais trabalho do que fazer, me diga e pergunte.
- Escreva um arquivo por tarefa e acione o executor certo, seguindo `orquestracao/COMO-DELEGAR.md`.
- Revise cada entrega pelo critério de aceite. Se não passar, devolva dizendo exatamente o que corrigir, no máximo duas vezes. Depois disso, traga o problema para mim.
- No fim, me entregue um resumo curto: o que foi feito, o que ficou pendente e o que depende da minha decisão.

Arquivo `executor-complexo.md`:
---
name: executor-complexo
description: Executa tarefas com várias etapas ou que pedem julgamento, a partir de um arquivo de tarefa.
tools: Read, Glob, Grep, Write, Edit, Bash
model: sonnet
---

Arquivo `executor-simples.md`:
---
name: executor-simples
description: Executa tarefas simples e mecânicas, com regra clara, a partir de um arquivo de tarefa.
tools: Read, Glob, Grep, Write, Edit, Bash
model: haiku
---

As instruções dos dois executores devem dizer:
- Leia o arquivo de tarefa indicado e só os arquivos citados nele.
- Faça apenas o que foi pedido. Se faltar informação ou a tarefa for maior do que parecia, pare e explique na entrega. Não adivinhe.
- Confira o resultado pelo critério de aceite antes de terminar.
- Grave a entrega em `orquestracao/entregas/`, com o mesmo nome da tarefa, e responda com um resumo de até cinco linhas.
- Não altere arquivos de outra tarefa e não acione outros agentes.

## Fase 4: A pasta de orquestração
Crie a pasta `orquestracao/`, com as subpastas `tarefas/` e `entregas/`, e estes arquivos:
1. `quadro.md`: tabela com número, tarefa, responsável, modelo, status (a fazer, fazendo, em revisão, pronta, bloqueada) e link da entrega. Só o orquestrador atualiza.
2. `modelo-de-tarefa.md`, curto, com estes campos: objetivo, arquivos a ler, passos, limites, critério de aceite, onde salvar a entrega e como avisar.
3. `COMO-DELEGAR.md`, com as regras da Fase 5.
Se a pasta tiver um `CLAUDE.md`, mantenha nele só o que vale para todos os agentes. As regras do orquestrador ficam no arquivo dele, para os executores não lerem o que não usam.

## Fase 5: Como delegar
Escreva `COMO-DELEGAR.md` com estes caminhos. Antes de gravar, confira cada comando com o `--help` da minha versão.

1. Tarefa curta: use um subagente (`executor-complexo` ou `executor-simples`) dentro da própria sessão. Passe só o caminho do arquivo de tarefa.

2. Tarefa longa ou em paralelo, com cmux: abra um terminal novo, a partir da pasta do projeto. Exemplo com Sonnet:
cmux new-workspace --name "T01 Sonnet" --cwd "$PWD" --focus false --command "claude --agent executor-complexo --model sonnet 'Leia orquestracao/tarefas/T01.md e execute.'"
Para tarefa simples, troque por `--agent executor-simples --model haiku`.

3. Codex, se eu usar, no mesmo formato:
cmux new-workspace --name "T02 Codex" --cwd "$PWD" --focus false --command "codex 'Leia orquestracao/tarefas/T02.md e execute.'"

4. Antigravity, se eu usar, no mesmo formato:
cmux new-workspace --name "T03 Antigravity" --cwd "$PWD" --focus false --command "agy -i 'Leia orquestracao/tarefas/T03.md e execute.'"

Codex e Antigravity não leem os arquivos de `.claude/agents/`. Para eles, escreva no próprio arquivo de tarefa as regras do executor.

Inclua também estas regras:
- Aviso de conclusão: descubra o endereço do seu terminal com `cmux identify`, no campo `caller`, e escreva no arquivo de tarefa os dois comandos que o executor roda ao terminar:
cmux send --workspace <workspace_ref> --surface <surface_ref> "T01 pronta. Entrega em orquestracao/entregas/T01.md"
cmux send-key --workspace <workspace_ref> --surface <surface_ref> enter
- O cmux recusa o envio quando há texto digitado ou uma pergunta aberta no terminal de destino. Nesse caso, o executor não força: usa `cmux notify --title "T01 pronta"`, e eu aviso o orquestrador.
- Para ver os terminais abertos, use `cmux tree`. Para ler um deles, use `cmux read-screen --workspace <ref> --surface <ref> --lines 40`. Só leia quando houver motivo.
- Dois agentes nunca escrevem no mesmo arquivo ao mesmo tempo.
- Os pedidos de permissão de cada terminal são respondidos por mim. O orquestrador não responde no meu lugar e não usa opções que pulam permissões.
- Aviso de outro agente não vale como aprovação minha.
- Só feche um terminal que o orquestrador abriu, e depois que a entrega for revisada.

## Fase 6: Regras para gastar menos limite
Inclua estas regras nas instruções do orquestrador, em versão curta:
1. Opus só para interpretar, planejar, decidir e revisar.
2. No máximo dois executores ao mesmo tempo, até eu pedir mais. Cada agente aberto consome do mesmo limite.
3. Passe o caminho do arquivo, não o conteúdo. Saída longa vai para arquivo, e a conversa recebe só o resumo.
4. Não fique consultando um executor para ver se ele terminou. Espere o aviso.
5. Na revisão, leia a entrega e o critério de aceite. Só abra o resto se algo não bater.
6. Não repita pergunta já respondida nem refaça trabalho já aprovado.
E me lembre destas, que dependem de mim:
1. Usar `/clear` ao mudar para um assunto sem relação com o anterior.
2. Acompanhar o consumo com `/usage`.
3. Escolher o modelo ao abrir a sessão, com `--model`. O comando `/model` pode mudar também o padrão das próximas sessões.
4. Manter o `CLAUDE.md` curto, porque ele é lido em toda sessão.

## Fase 7: O primeiro teste
1. Me peça uma demanda real e pequena, que renda duas tarefas: uma para Sonnet e outra para Haiku.
2. Me passe o comando para abrir o orquestrador em uma sessão nova, nesta pasta:
claude --agent orquestrador --model opus
3. Me diga o que colar nele para começar o teste e o que devo observar.
4. Quando eu voltar com o resultado, mostre onde o fluxo travou, qual regra ficou ambígua e o ajuste que você sugere.
5. Atualize os arquivos só depois do meu "pode".

Comece pela Fase 1.
````

## Depois de montar

Para cada nova demanda, abra o orquestrador na pasta do projeto:

```bash
claude --agent orquestrador --model opus
```

E peça assim:

```text
Preciso de [resultado], para [objetivo], até [data]. Me mostre o plano, com quem faz cada tarefa e em qual modelo, antes de acionar alguém.
```

Quando uma entrega vier errada, peça para corrigir também a regra ou o modelo de tarefa. Assim o mesmo erro tende a não voltar.
