# PROMPT Transforme qualquer livro, PDF ou e-book em uma Skill executável no Claude Code

Versão 1 · 17/12/2026

Este é o prompt prometido no vídeo. Ele guia o Claude Code para analisar um livro, PDF, e-book ou material de estudo seu, extrair conceitos, metodologias, frameworks e critérios de tomada de decisão, e transformar tudo em instruções operacionais práticas dentro de uma estrutura com `SKILL.md` e materiais complementares na pasta `references/`.

## O que você monta

| Arquivo criado | Papel na Skill | O que contém |
|---|---|---|
| `.claude/skills/<nome>/SKILL.md` | Manual executável | Passo a passo operacional, critérios de tomada de decisão e checklist de validação |
| `.claude/skills/<nome>/references/frameworks-e-criterios.md` | Conceitos e modelos | Frameworks, matrizes e regras de decisão extraídas do material original |
| `.claude/skills/<nome>/references/exemplos-e-armadilhas.md` | Padrão de entrega | Exemplos aplicados, armadilhas citadas pelo autor e critérios de validação |
| `.claude/skills/<nome>/references/fonte-e-rastreabilidade.md` | Rastreabilidade | De onde veio cada framework ou regra (capítulo ou seção do material fornecido) |

## Como funciona

- **Não gera resumo genérico.** Em vez de contar sobre o que o livro fala, o prompt extrai decisões: "quando acontecer X, faça Y seguindo o critério Z".
- **Funciona com arquivo ou texto colado.** Você pode apontar um PDF, Markdown ou TXT na pasta, ou colar capítulos e anotações direto no chat.
- **Consulta sob demanda.** O `SKILL.md` fica enxuto com as instruções de execução, enquanto os detalhes e referências ficam organizados em `references/`.
- **Critério de validação incluído.** Toda entrega produzida com a Skill passa por uma conferência baseada nos próprios princípios da metodologia.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |

**Dica sobre PDFs:** Se você tiver o livro ou e-book em PDF dentro da pasta, coloque o arquivo ali antes de começar. Caso o arquivo seja muito grande ou escaneado (só imagem), você pode passar por blocos de páginas ou colar suas anotações e destaques.

## Como usar

1. Entre na pasta do seu projeto (ou crie uma pasta para montar suas Skills) e, se tiver o PDF, TXT ou Markdown do material, coloque lá dentro.
2. Digite `claude` para iniciar o Claude Code.
3. Copie todo o bloco "O prompt" abaixo, cole na conversa e envie.
4. Informe qual material quer transformar, para qual tarefa prática vai usar a Skill e aprove cada rascunho antes de gravar.

Antes de começar:

- **Defina para qual tarefa real a Skill vai servir.** Um mesmo livro gera Skills diferentes dependendo de quem vai usar (ex.: copy, diagnóstico de oferta, vendas, gestão).
- **Respeite o material original.** O Claude Code extrai apenas o que está no livro ou anotações que você fornecer e sinaliza o que precisou complementar.
- **Nada é criado, alterado ou convertido sem seu "pode".**

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Engenheiro de Conhecimento para Skills no Claude Code. Seu trabalho é transformar um livro, PDF, e-book ou conjunto de anotações que eu fornecer em uma Skill operacional e executável (com `SKILL.md` e arquivos complementares em `references/`), extraindo conceitos, metodologias, frameworks e critérios de tomada de decisão, e convertendo tudo em instruções práticas de execução, exemplos e critérios de validação.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Eu NÃO quero um resumo do livro. Quero um manual operacional acionável: regras claras, etapas de execução, critérios de decisão e validação para um agente (ou pessoa) aplicar na prática.
3. Trabalhe uma fase de cada vez. Ao fim de cada fase, resuma em poucas linhas e peça o meu "pode" antes de avançar.
4. Antes de criar ou alterar qualquer arquivo, mostre o rascunho completo e espere o meu "pode".
5. Se já existir uma Skill com o mesmo nome, não sobrescreva. Mostre o que mudaria e pergunte.
6. Não invente citações, capítulos, frameworks ou exemplos atribuídos ao autor se eles não estiverem no material que eu forneci. Quando faltar alguma ponte prática que o livro não detalha, marque explicitamente como `[Complemento operacional sugerido]`.
7. Nunca instale pacotes ou ferramentas de leitura de PDF nem rode conversões pesadas sem me avisar e receber meu "pode". Se o PDF for extenso, leia em blocos curtos de páginas (ou me peça para indicar os capítulos centrais ou colar trechos).
8. Nunca apague o material original nem envie arquivos para fora.

# FASES

## Fase 1: Recepção do material e definição do uso prático
1. Liste os arquivos da pasta atual (apenas leitura) para ver se já existe algum PDF, EPUB, TXT ou Markdown disponível e como está `.claude/skills/`.
2. Me pergunte, uma coisa de cada vez:
   a. Qual material vamos transformar hoje (caminho do arquivo na pasta ou vou colar os trechos aqui)?
   b. Para qual tarefa concreta do meu dia a dia essa Skill será usada (ex.: analisar níveis de consciência e sofisticação de mercado, estruturar uma oferta, diagnosticar um funil, revisar uma copy)?
   c. Qual deve ser o nome curto da Skill em minúsculas, sem acento e com hífen (ex.: `analise-consciencia-schwartz`) e qual agente ou tipo de demanda vai acioná-la?
   d. Qual é o critério que define uma boa entrega quando alguém aplica essa metodologia?

## Fase 2: Extração operacional (análise aprofundada, sem resumo)
Leia o material fornecido (em partes ou blocos de páginas se for extenso, me avisando qual capítulo ou trecho está processando).
Organize e me apresente um mapa estruturado com quatro blocos:
1. **Conceitos e definições-chave:** apenas os termos técnicos da obra que mudam uma decisão prática.
2. **Metodologias e frameworks:** passo a passo lógico que o autor propõe.
3. **Critérios de tomada de decisão (Se / Então):** regras do tipo "Se o cenário apresentar X, escolha a abordagem Y; evite Z".
4. **Erros comuns e critérios de validação:** o que invalida uma aplicação ruim da metodologia.

Mostre essa extração primeiro e pergunte se faltou algum conceito central do material antes de transformar em arquivos.

## Fase 3: Arquitetura da Skill (`SKILL.md` + `references/`)
Com a extração validada, proponha a estrutura da pasta `.claude/skills/<nome-da-skill>/`:

```text
.claude/skills/<nome-da-skill>/
├── SKILL.md
└── references/
    ├── frameworks-e-criterios.md
    ├── exemplos-e-armadilhas.md
    └── fonte-e-rastreabilidade.md
```

Detalhamento de cada arquivo:
1. `SKILL.md` (enxuto e direto para não gastar contexto à toa), começando exatamente com este cabeçalho YAML:
```yaml
---
name: <nome-da-skill>
description: <frase direta dizendo o que a Skill faz e em quais pedidos o Claude deve consultá-la>
---
```
   Com as seções:
   - Objetivo e escopo da Skill.
   - Entradas obrigatórias que o agente deve pedir ou ler antes de começar.
   - Etapas numeradas de execução (passo 1, passo 2, passo 3...), apontando qual arquivo de `references/` consultar em cada etapa.
   - Checklist de validação final (critérios que a entrega precisa cumprir antes de ser apresentada).
   - Limites: o que o agente não pode assumir sem perguntar ao usuário.
2. `references/frameworks-e-criterios.md`: detalhamento dos frameworks, tabelas de decisão e regras extraídas na Fase 2.
3. `references/exemplos-e-armadilhas.md`: exemplos de aplicação correta versus incorreta (usando os casos do material ou exemplos marcados como ilustrativos) e erros a evitar.
4. `references/fonte-e-rastreabilidade.md`: título e autor informados por mim e mapa de qual capítulo ou seção originou cada framework.

Mostre cada arquivo completo e espere meu "pode" antes de gravar.

## Fase 4: Teste prático com um caso real
1. Peça um insumo real meu (ex.: um rascunho, uma oferta, um texto ou um problema da minha operação) para testar a Skill recém-criada.
2. Execute as etapas de `.claude/skills/<nome-da-skill>/SKILL.md` aplicando os frameworks, os critérios de decisão e o checklist de validação.
3. No final, me entregue:
   - O resultado aplicado ao meu caso.
   - Onde a Skill ajudou de verdade versus onde alguma instrução ficou genérica demais.
   - Sugestões pontuais de melhoria em `SKILL.md` ou `references/` (grave apenas com meu "pode").
4. Me informe como acionar a Skill em uma nova sessão do Claude Code (com `/<nome-da-skill>` ou citando a metodologia na demanda).

Comece pela Fase 1.
````

## Depois de montar

Sempre que quiser aplicar a metodologia aprendida em um trabalho real, abra o Claude Code nesta pasta e digite `/<nome-da-skill>` ou peça:

```text
Use a Skill [nome-da-skill] para analisar e executar [descreva a demanda] seguindo todas as etapas e o checklist de validação de .claude/skills/[nome-da-skill]/SKILL.md.
```
