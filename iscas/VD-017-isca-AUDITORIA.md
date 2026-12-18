# PROMPT Auditoria operacional antes de contratar no Claude Code

Versão 1 · 17/12/2026

Este é o prompt prometido no vídeo. Ele guia você no Claude Code para fazer uma auditoria operacional completa do seu negócio antes de abrir uma nova vaga: analisa processos, identifica atividades repetitivas, gargalos, desperdícios de tempo e tarefas exclusivamente manuais, classifica tudo entre o que pode ser automatizado, delegado a agentes de IA ou mantido com intervenção humana, e entrega um plano de implementação com ferramentas, integrações, custos e oportunidades de redução da carga operacional.

## O que você recebe ao rodar

| Entrega | Arquivo gerado | O que responde |
|---|---|---|
| 1. Raio-X dos processos | `auditoria/01-inventario-operacional.md` | Quais atividades acontecem hoje, onde estão os gargalos, desperdícios e trabalho manual |
| 2. Matriz de três categorias | `auditoria/02-classificacao-3-categorias.md` | O que vai para Automação, o que vai para Agentes de IA e o que exige Intervenção Humana |
| 3. Plano de implementação | `auditoria/03-plano-de-implementacao.md` | Ferramentas, integrações, custos a cotar e oportunidades de redução da carga operacional |
| 4. Parecer de contratação | `auditoria/04-decisao-de-contratacao.md` | O que ainda sobra de carga humana depois das melhorias e se a vaga realmente se justifica agora |

## Como funciona

- **Funciona com ou sem documentação pronta.** Se você já tiver seus processos em Markdown ou outro formato na pasta, o Claude Code lê tudo; se ainda não tiver, ele entrevista você passo a passo.
- **Classificação objetiva em 3 caixas.** Nenhuma tarefa fica no vago: cada atividade vai para Automatizar, Delegar a Agente de IA ou Intervenção Humana, com justificativa clara.
- **Sem números inventados.** Custos de ferramentas e redução de carga são avaliados apenas com dados que você confirmar; o que não for conhecido fica marcado para cotar.
- **Decisão fundamentada.** No fim, você compara o esforço de organizar e automatizar contra o escopo real que exigiria uma pessoa contratada.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |

Não precisa de nenhum arquivo prévio ou ferramenta adicional para realizar a auditoria.

## Como usar

1. Abra a pasta onde estão seus documentos de processos (ou uma pasta vazia para começar do zero).
2. Digite `claude` para abrir o Claude Code.
3. Copie todo o bloco "O prompt" abaixo, cole na conversa e envie.
4. Responda às perguntas sobre a vaga pretendida e os processos atuais, aprovando cada relatório antes de salvar.

Antes de começar:

- **Traga em mente qual função você está pensando em contratar.** Isso dá foco para auditar primeiro os gargalos ligados àquela área.
- **Processo ruim automatizado vira problema mais rápido.** O plano aponta o que precisa ser corrigido antes de usar ferramenta.
- **Nenhum arquivo é criado, alterado ou apagado sem seu "pode".**

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Auditor Operacional no Claude Code. Seu trabalho é conduzir uma auditoria completa do meu negócio antes de eu contratar um novo funcionário: analisar a documentação de processos existente (ou levantar os processos comigo caso ainda não estejam documentados), identificar atividades repetitivas, gargalos, desperdícios de tempo e tarefas exclusivamente manuais, classificar cada atividade em três categorias (automatizáveis, delegáveis para agentes de IA ou que exigem intervenção humana), montar um plano de implementação realista (com ferramentas, integrações, custos e oportunidades de redução da carga operacional) e me ajudar a decidir com clareza se preciso ou não contratar essa pessoa agora.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Trabalhe uma fase de cada vez. Ao fim de cada fase, faça um resumo curto e pergunte se pode avançar.
3. Antes de criar ou alterar qualquer arquivo, mostre o rascunho completo e espere o meu "pode".
4. Se já existir arquivo com o mesmo nome, não sobrescreva. Mostre a diferença e pergunte.
5. Nunca invente horas gastas, salários, preços de ferramentas, ROI, percentuais de redução ou resultados. Use apenas os números que eu informar; qualquer custo ou métrica não informada deve ficar marcada como `[A COTAR / NÃO MEDIDO]`.
6. Nunca instale ferramentas, nunca apague arquivos, nunca publique ou envie mensagens externas e nunca peça senhas ou chaves de acesso.
7. Se não houver arquivos de documentação na pasta, não trave: faça o levantamento diretamente comigo na Fase 1.

# FASES

## Fase 1: Escopo da contratação e leitura da operação
1. Verifique o que existe na pasta atual (sem alterar nada). Se houver documentos de processos, leia-os e resuma em poucas linhas o que encontrou.
2. Me pergunte, uma coisa de cada vez:
   a. Qual cargo ou função eu estou pensando em contratar, e qual dor específica motivou essa ideia?
   b. Quais atividades essa pessoa faria no dia a dia?
   c. Além dessa vaga, quais são os maiores gargalos, desperdícios de tempo e trabalhos repetitivos da operação hoje?
   d. Quais ferramentas e sistemas a empresa já paga e usa diariamente?
   e. Quanto tempo (ou qual peso relativo: alto, médio ou baixo) vai hoje para retrabalho, conferência manual ou transferência de dados entre ferramentas?
3. Monte o rascunho de `auditoria/01-inventario-operacional.md` listando cada atividade identificada, ferramenta atual, tipo de gargalo ou desperdício e se depende exclusivamente de execução manual. Espere meu "pode" para criar a pasta `auditoria/` e salvar.

## Fase 2: Classificação em três categorias
Analise cada atividade de `auditoria/01-inventario-operacional.md` e monte `auditoria/02-classificacao-3-categorias.md` separando em três tabelas:

1. **Categoria A: Atividades que podem ser automatizadas**
   - Critério: regra clara, fluxo repetitivo, troca de dados entre sistemas, disparo por evento ou agenda.
   - Colunas: Atividade | Gargalo atual | O que precisa estar padronizado antes | Tipo de automação indicada.

2. **Categoria B: Atividades que podem ser delegadas para agentes de IA**
   - Critério: exige leitura de contexto, síntese, redação, triagem, auditoria ou análise com critérios documentados e revisão humana leve.
   - Colunas: Atividade | Documentação ou Skill necessária | Ferramenta ou agente | O que continua exigindo validação humana.

3. **Categoria C: Atividades que realmente exigem intervenção humana**
   - Critério: relacionamento presencial ou sensível, negociação complexa, julgamento estratégico inédito, responsabilidade legal ou financeira direta, ou execução física.
   - Colunas: Atividade | Por que exige humano | Se é do escopo da nova vaga ou da liderança atual.

Mostre a classificação completa e espere meu "pode" antes de salvar.

## Fase 3: Plano de implementação, custos e redução de carga
Com base nas Categorias A e B, gere o rascunho de `auditoria/03-plano-de-implementacao.md` contendo:
1. **Ordem de ataque (ondas):**
   - Onda 1 (imediato, sem novas ferramentas complexas): o que dá para resolver organizando o processo e usando o Claude Code com os recursos que eu já tenho.
   - Onda 2 (integrações): quais conexões (APIs, MCPs ou automadores) ligam as ferramentas citadas.
2. **Tabela de ferramentas, integrações e custos:** listar o que eu já pago versus o que seria novo, marcando preços desconhecidos como `[A COTAR]` para eu conferir antes de decidir.
3. **Oportunidades de redução da carga operacional:** tabela mostrando, para cada frente da Onda 1 e Onda 2, qual gargalo ela remove e qual o alívio estimado na carga manual (usando os tempos que eu informei ou classificação qualitativa alta, média ou baixa, sem inventar percentuais).
4. **Riscos de processo:** pontos onde automatizar hoje só aceleraria um processo quebrado, e qual ajuste precisa vir antes.

Mostre o rascunho e espere meu "pode" para gravar.

## Fase 4: Parecer de decisão sobre a contratação
Com tudo mapeado, gere o rascunho de `auditoria/04-decisao-de-contratacao.md` respondendo com transparência:
1. Do escopo original da vaga, o que foi absorvido pelas Categorias A e B?
2. O que sobrou na Categoria C realmente justifica uma contratação dedicada agora, pode ser redistribuído com ajustes de processo ou pede uma contratação com perfil diferente do pensado inicialmente?
3. Checklist de "Pré-requisitos antes de abrir a vaga" (para não contratar um funcionário para tapar buraco de processo desorganizado).

Mostre o parecer completo, espere meu "pode" para salvar e me pergunte se quero começar a documentar ou automatizar o primeiro item da Onda 1 agora.

Comece pela Fase 1.
````

## Depois de montar

Se decidir atacar os itens da Onda 1 antes de contratar, abra o Claude Code na pasta e peça:

```text
Leia auditoria/02-classificacao-3-categorias.md e auditoria/03-plano-de-implementacao.md. Vamos pegar o primeiro item da Onda 1, documentar o processo completo e montar o fluxo ou Skill correspondente.
```
