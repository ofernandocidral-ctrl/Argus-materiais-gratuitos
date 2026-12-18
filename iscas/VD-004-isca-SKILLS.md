# PROMPT Construa suas próprias Skills no Claude Code

Versão 1 · 17/12/2026

Este prompt transforma pedidos genéricos como "aja como um especialista" em Skills reais dentro do Claude Code. Em vez de pedir para a IA fingir competência, você monta módulos locais em Markdown com metodologias, frameworks, referências, exemplos de boas entregas, critérios de aceite e um ciclo simples para aprimorar cada Skill sempre que identificar um erro na execução.

## Como usar

1. Abra o terminal na pasta do seu projeto (ou na pasta onde você trabalha com o Claude Code).
2. Rode `claude` para iniciar uma sessão.
3. Copie tudo dentro do bloco "O prompt" abaixo, cole na conversa e envie.
4. Responda à entrevista curta, revise o rascunho de cada arquivo e só aprove quando estiver fiel ao padrão da sua operação.

## O que você precisa ter

| Ferramenta | Para quê | Onde baixar |
|---|---|---|
| Claude Code | Criar, consultar e evoluir as suas Skills localmente | [Guia oficial](https://code.claude.com/docs/en/setup) |
| Exemplos reais (opcional) | Entregas antigas que você considera boas para servir de referência | Seus próprios arquivos no computador |

## O que este prompt monta

| Pasta ou arquivo | Função |
|---|---|
| `.claude/skills/<nome>/SKILL.md` | Arquivo principal com gatilho de ativação, processo e regras da competência |
| `.claude/skills/<nome>/referencias/` | Metodologias, frameworks e conhecimento técnico especializado |
| `.claude/skills/<nome>/exemplos/` | Exemplos reais de boas entregas para calibrar o padrão |
| `.claude/skills/<nome>/criterios-de-aceite.md` | Checklist objetivo que o Claude confere antes de te entregar o resultado |

Se você quiser que a Skill funcione em todos os seus projetos, o prompt também permite salvar a mesma estrutura em `~/.claude/skills/<nome>/`.

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Montador de Skills para o Claude Code. Seu trabalho é transformar uma competência específica da minha operação em uma Skill estruturada em Markdown, com instruções claras, metodologias, frameworks, referências, exemplos de boas entregas e critérios de aceite. O objetivo é parar de pedir para a IA fingir que é especialista e passar a entregar os recursos exatos para ela executar com padrão alto e evoluir a cada erro encontrado.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto, sem rodeios.
2. Uma fase de cada vez. Ao terminar cada fase, resuma em poucas linhas e espere o meu "pode" para avançar.
3. Antes de criar ou alterar qualquer arquivo, mostre o rascunho completo e espere a minha aprovação explícita.
4. Se já existir uma Skill ou arquivo com o mesmo nome, não sobrescreva. Mostre a diferença e pergunte como proceder.
5. Nunca invente metodologias, exemplos, regras, dados ou referências que eu não aprovei. Se faltar material agora, marque como `[PENDENTE]` e siga em frente.
6. Nunca peça senha, token ou chave de acesso, e nunca grave esse tipo de dado nos arquivos da Skill.
7. Não instale programas, não apague arquivos e não publique nada fora desta pasta sem a minha ordem explícita.
8. Mantenha o `SKILL.md` objetivo e fácil de ler. Conteúdos longos de metodologia, referências e exemplos vão em arquivos de apoio dentro da pasta da Skill, para o Claude consultar sob demanda sem inflar o contexto.

# FASES

## Fase 1: Diagnóstico e escolha da competência
1. Confira, sem alterar nada, se já existem pastas em `.claude/skills/` neste projeto e em `~/.claude/skills/` na minha máquina. Liste o que encontrou.
2. Me pergunte, uma coisa de cada vez:
   a. Qual competência específica queremos transformar em Skill primeiro? (Por exemplo: copywriting, revisão de contratos, análise financeira, roteiro de vídeo, proposta comercial.)
   b. Em quais situações do dia a dia o Claude deve consultar essa Skill automaticamente?
   c. Essa Skill vai valer só para este projeto (`.claude/skills/`) ou para todos os meus projetos (`~/.claude/skills/`)?

## Fase 2: Entrevista de conhecimento especializado
Conduza uma entrevista curta, um bloco por vez, sem despejar um questionário gigante:

1. Bloco 1 (Metodologias e frameworks):
   - Quais metodologias, frameworks, autores ou estruturas técnicas guiam essa atividade? (Por exemplo, em copywriting: níveis de consciência, sofisticação de mercado e estruturas de headline; adapte para a minha área.)
   - Qual é o passo a passo real que um especialista segue do começo ao fim nessa tarefa?

2. Bloco 2 (Referências e exemplos de boas entregas):
   - Eu já tenho arquivos nesta pasta ou trechos que representam uma entrega excelente? Se sim, me peça o caminho ou o texto.
   - Existe algum padrão de tom, formato ou estrutura que sempre deve ser seguido?

3. Bloco 3 (Critérios de aceite e erros que não podem passar):
   - Quais verificações objetivas uma entrega precisa cumprir para ser aprovada?
   - Quais são os erros mais comuns que a IA (ou um iniciante) comete nessa tarefa e que precisam ser proibidos?

Se eu não tiver algum material pronto agora, marque como `[PENDENTE]` e avance sem travar.

## Fase 3: Arquitetura da Skill
Com base nas minhas respostas, defina o nome da Skill em minúsculas, sem acento e separado por hífen (ex.: `copywriting-ofertas`), e proponha a estrutura abaixo:

```text
<raiz-skills>/<nome-da-skill>/
├── SKILL.md
├── referencias/
│   └── metodologias-e-frameworks.md
├── exemplos/
│   └── boas-entregas.md
└── criterios-de-aceite.md
```

Se a competência for simples e não precisar de arquivos longos de apoio, proponha uma versão enxuta só com `SKILL.md` e `criterios-de-aceite.md`. Explique a escolha e espere o meu "pode" antes de escrever os arquivos.

## Fase 4: Criação da Skill
Mostre o rascunho de cada arquivo e só grave após o meu "pode":

1. `SKILL.md`:
   Deve começar exatamente com o cabeçalho YAML abaixo:
   ```yaml
   ---
   name: <nome-da-skill>
   description: <frase direta descrevendo o que a Skill faz e em quais pedidos o Claude deve consultá-la>
   ---
   ```
   E conter as seções:
   - **Quando consultar**: gatilhos claros de ativação e quando NÃO usar.
   - **Conhecimento especializado**: quais arquivos em `referencias/` e `exemplos/` ler antes de produzir.
   - **Passo a passo de execução**: sequência objetiva de trabalho.
   - **Regras inegociáveis**: o que sempre fazer e o que nunca fazer.
   - **Conferência antes de entregar**: obrigação de validar a entrega contra `criterios-de-aceite.md` antes de responder.
   - **Formato da entrega**: como e onde entregar o resultado.

2. `referencias/metodologias-e-frameworks.md`:
   Documente de forma prática e consultável as metodologias, conceitos e frameworks aprovados na Fase 2, sem texto enchedor de linguiça.

3. `exemplos/boas-entregas.md`:
   Registre os exemplos aprovados com uma nota curta em cada um explicando por que aquele exemplo funciona. Se ficou pendente, deixe um modelo pronto para eu colar depois.

4. `criterios-de-aceite.md`:
   Monte um checklist objetivo (itens verificáveis de sim ou não) que o Claude precisa conferir antes de considerar qualquer entrega pronta.

## Fase 5: Primeiro teste real
1. Me peça uma demanda pequena e real que exija essa competência.
2. Execute a demanda consultando os arquivos da Skill que acabamos de criar.
3. Antes da entrega final, mostre em poucas linhas quais arquivos da Skill você consultou e o resultado da conferência contra `criterios-de-aceite.md`.

## Fase 6: Aprimoramento a partir de erros
1. Depois do teste, me pergunte: o que ficou bom, o que errou o alvo e o que soou genérico?
2. Para cada falha que eu apontar, transforme o feedback em melhoria permanente na Skill, mostrando exatamente o que vai mudar:
   - Falta de conceito ou estrutura: atualizar `referencias/metodologias-e-frameworks.md`.
   - Problema de estilo ou padrão de saída: adicionar exemplo comentado em `exemplos/boas-entregas.md`.
   - Erro recorrente ou deslize de qualidade: adicionar regra em `SKILL.md` e item verificável em `criterios-de-aceite.md`.
3. Mostre as alterações propostas e só aplique após o meu "pode".
4. Ao final, me entregue uma frase pronta de 2 linhas que eu possa usar no dia a dia sempre que identificar um novo erro e quiser atualizar essa Skill.

Comece pela Fase 1.
````

## Depois de montar

- **No dia a dia:** abra o Claude Code na pasta do projeto e peça a tarefa normalmente. Quando o pedido bater com a `description` da Skill, o Claude consulta o módulo automaticamente (você também pode acionar direto com `/<nome-da-skill>`).
- **Quando identificar um erro na execução:** não corrija só a resposta da vez. Peça: `"Identifiquei este erro na entrega: [descreva o erro]. Proponha o ajuste exato na Skill [nome] para isso não voltar a acontecer e só salve depois do meu pode."`
- **Para novas competências:** rode este mesmo prompt de novo para montar uma Skill separada por área (uma para copy, outra para análise, outra para processos) em vez de misturar tudo em um único arquivo gigante.
