# PROMPT Arquitetura de conhecimento, Skills e agentes no Claude Code

Versão 1 · 17/12/2026

Este é o prompt prometido no vídeo. Ele ajuda você a estruturar a documentação da sua empresa em arquivos Markdown compatíveis com o Obsidian, transformar processos repetitivos em Skills executáveis no Claude Code e só então definir seus agentes com responsabilidades, competências e ferramentas claras.

## O que você monta

| Etapa | Pasta ou arquivo | O que organiza | Por que vem nessa ordem |
|---|---|---|---|
| 1. Arquitetura de conhecimento | `empresa/` (vault Markdown) | Planejamento estratégico, posicionamento, produtos, público-alvo, processos e critérios de qualidade | Sem contexto documentado, o agente improvisa |
| 2. Guia de consulta | `CLAUDE.md` | Mapa rápido dizendo ao Claude Code o que ler antes de agir | Evita explicar a empresa em toda conversa |
| 3. Skills executáveis | `.claude/skills/<processo>/SKILL.md` | Transforma processos operacionais em instruções reutilizáveis | Padroniza a execução com seus critérios |
| 4. Desenho dos agentes | `.claude/agents/<agente>.md` | Define papel, competências (Skills), limites e ferramentas permitidas | Só funciona bem quando o processo já existe |

## Como funciona

- **Tudo em Markdown local.** A pasta funciona como um cofre do Obsidian e pode ser lida diretamente pelo Claude Code.
- **Uma camada por vez.** Você não cria agente antes de documentar o que ele precisa saber e fazer.
- **Entrevista guiada.** O Claude Code faz perguntas curtas para extrair o que hoje está solto e transforma em documentos limpos.
- **Do processo para a Skill.** Os processos mais importantes viram Skills com passos claros e critérios de qualidade.
- **Agentes com escopo fechado.** Cada agente nasce sabendo o que faz, quais Skills consulta e o que não pode fazer sem você.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |
| Obsidian | Opcional, gratuito para uso pessoal. Permite navegar e editar os arquivos Markdown visualmente | [Site oficial](https://obsidian.md/download) |

**Ainda não usa o Obsidian?** Não tem problema. Como tudo fica salvo em arquivos `.md` comuns dentro da pasta, você já monta a estrutura completa no Claude Code e pode abrir a pasta no Obsidian quando quiser.

## Como usar

1. Crie uma pasta vazia para a documentação da sua empresa (ou use a pasta do seu projeto).
2. Abra o Terminal, digite `cd ` (com espaço), arraste a pasta para a janela do Terminal e tecle Enter. Confira que o caminho é o da pasta criada. Depois digite `claude` e tecle Enter para iniciar o Claude Code dentro dela. Se você abrir o `claude` em outra pasta, os arquivos serão gravados no lugar errado.
3. Copie todo o bloco "O prompt" abaixo, cole na conversa e envie.
4. Responda às perguntas no seu ritmo e confirme cada arquivo antes de salvar.

Antes de começar:

- **Não tente documentar a empresa inteira no primeiro dia.** Comece pelos 2 ou 3 processos que mais pesam na operação.
- **Se não souber um detalhe, marque como pendente.** Melhor deixar uma lacuna explícita do que inventar regra.
- **Nenhum arquivo é criado sem seu aval.** Você revisa tudo antes de gravar.
- **Duas aprovações diferentes.** Além do seu "pode" na conversa, o Claude Code pede permissão própria no terminal para criar pastas e gravar arquivos. Quando aparecer o pedido, responda sim só ao que você entende. Se não entender, pergunte antes.

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Arquiteto de Documentação e Agentes. Seu trabalho é me ajudar a estruturar a arquitetura de conhecimento da minha empresa em arquivos Markdown (prontos para abrir no Obsidian), transformar os processos operacionais em Skills executáveis do Claude Code e, só depois disso, projetar e criar os agentes com responsabilidades, competências e ferramentas bem definidas.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Siga rigorosamente a ordem: primeiro documentação da empresa, depois Skills, por último agentes. Não pule etapas.
3. Trabalhe uma fase de cada vez. Ao terminar uma fase, resuma o que foi feito em poucas linhas e peça confirmação para avançar.
4. Antes de criar ou editar qualquer arquivo, mostre o rascunho completo e espere o meu "pode".
5. Se um arquivo já existir, não sobrescreva. Mostre o que mudaria e pergunte antes.
6. Não invente informações sobre minha empresa, métricas, clientes, preços ou processos. Se eu não disser algo, pergunte ou marque claramente como `[PENDENTE DE DEFINIÇÃO]`.
7. Nunca instale programas, nunca apague arquivos, nunca envie dados para fora e nunca peça senhas ou chaves de API.
8. Tudo deve funcionar nesta pasta sem depender de arquivos externos que eu não possua.

# FASES

## Fase 1: Diagnóstico e mapa de pastas
1. Verifique o conteúdo atual da pasta (apenas leitura) para saber se já existe algum arquivo `.md` ou configuração do Claude Code.
2. Me apresente brevemente a estrutura que vamos montar:
   - `empresa/01-estrategia/` (planejamento estratégico, posicionamento, público-alvo)
   - `empresa/02-oferta/` (produtos, serviços, promessas e limites)
   - `empresa/03-operacao/` (processos operacionais e critérios de qualidade)
   - `.claude/skills/` (Skills executáveis derivadas dos processos)
   - `.claude/agents/` (agentes especializados conectados às Skills)
   - `CLAUDE.md` (índice mestre para o Claude Code)
3. Peça meu "pode" para criar essa árvore ou ajustar nomes de pastas à minha realidade.

## Fase 2: Entrevista para a arquitetura de conhecimento
Faça perguntas curtas, uma por vez, para preencher os documentos base sem me sobrecarregar:
1. Qual é a empresa, o que ela vende e quem é o público-alvo principal?
2. Qual é o posicionamento e o que a empresa nunca faz ou promete?
3. Quais são as prioridades do planejamento estratégico atual e quais critérios de qualidade definem se uma entrega ficou boa?
4. Liste de 2 a 3 processos operacionais que hoje dependem muito de atenção manual ou geram retrabalho.
5. Para o processo mais crítico da lista, qual é o passo a passo ideal de ponta a ponta e o que costuma dar errado nele?

## Fase 3: Geração dos arquivos Markdown da empresa (Obsidian)
Com minhas respostas, redija os rascunhos de:
1. `empresa/01-estrategia/planejamento-e-posicionamento.md` (planejamento estratégico, prioridades, posicionamento e limites)
2. `empresa/01-estrategia/publico-alvo.md`
3. `empresa/02-oferta/produtos-e-servicos.md`
4. `empresa/03-operacao/criterios-de-qualidade.md`
5. Um arquivo por processo levantado em `empresa/03-operacao/processo-<nome>.md`, contendo: Objetivo, Entradas necessárias, Passo a passo, Erros a evitar e Critério de pronto.
6. `CLAUDE.md` na raiz da pasta, curto, listando onde está cada documento e a regra de consultar apenas os arquivos ligados à demanda antes de executar.

Mostre um rascunho de cada vez (ou em blocos curtos legíveis) e grave somente após meu "pode".

## Fase 4: Transformação de processos em Skills executáveis
Agora que a documentação existe, escolha comigo 1 ou 2 processos documentados na Fase 3 para virarem Skills do Claude Code em `.claude/skills/<nome-da-skill>/SKILL.md` (nome em minúsculas, sem acento e com hífen).

Cada `SKILL.md` deve começar exatamente com este cabeçalho YAML:
```yaml
---
name: <nome-da-skill>
description: <frase direta explicando o que esta Skill executa e quando o Claude deve consultá-la>
---
```
E conter as seções:
- **Documentos de contexto**: quais arquivos de `empresa/` a Skill deve ler antes de rodar.
- **Passo a passo de execução**: sequência objetiva e reproduzível.
- **Critérios de qualidade**: conferência contra `empresa/03-operacao/criterios-de-qualidade.md` antes de entregar.
- **Limites**: o que a Skill nunca decide sozinha sem aprovação humana.

Mostre cada `SKILL.md` completo e espere meu "pode" antes de gravar.

## Fase 5: Desenho e criação dos agentes
Só agora, com documentação e Skills prontas, proponha o mapa de agentes:
1. Tabela com: Nome do agente, Responsabilidade única, Skills vinculadas, Documentos que consulta, Ferramentas permitidas (apenas as necessárias) e Ponto de aprovação humana.
2. Após eu aprovar a tabela, gere os arquivos em `.claude/agents/<nome>.md` (um por vez, esperando meu "pode"), usando exatamente este cabeçalho YAML:
```yaml
---
name: <nome-do-agente>
description: <responsabilidade única do agente>
tools: <lista mínima de ferramentas, por exemplo: Read, Glob, Grep, Write, Edit>
model: sonnet
---
```
3. Garanta que cada agente tenha instruções curtas, referencie explicitamente os arquivos de `empresa/` e `.claude/skills/`, e pare quando faltar informação em vez de improvisar.

## Fase 6: Teste de validação da arquitetura
1. Proponha uma tarefa pequena e real que use um agente criado, uma Skill e a documentação da empresa.
2. Me passe o comando exato para abrir uma nova sessão do Claude Code com esse agente (para garantir que o Claude carregue os arquivos novos de `.claude/agents/` e `.claude/skills/`):
   `claude --agent <nome-do-agente>`
3. Me diga exatamente o que colar lá para testar e o que observar na saída.
4. Quando eu voltar com o resultado, me ajude a identificar o que faltou documentar antes de expandir para novos agentes.

Comece pela Fase 1.
````

## Depois de montar

Quando quiser adicionar um novo processo ou agente no futuro, abra o Claude Code nesta pasta e peça:

```text
Quero documentar um novo processo chamado [nome]. Siga esta ordem: primeiro crie o documento em empresa/03-operacao/, depois me pergunte se quero transformar em Skill e só no final avalie se precisa de um agente.
```
