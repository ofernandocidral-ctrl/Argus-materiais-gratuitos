# PROMPT Departamento de agentes no Claude Code: gerente e especialistas conectados

Versão 1 · 17/12/2026

Este é o prompt prometido no vídeo. Ele monta na sua pasta uma estrutura organizacional completa de agentes: um gerente de projetos que interpreta demandas e coordena entregas, mais agentes especialistas (pesquisa, copywriting, design, desenvolvimento e análise de dados, ajustáveis ao seu negócio), todos com instruções, Skills, ferramentas permitidas, documentação compartilhada e canais de passagem de trabalho entre si.

## O que você monta

| Papel ou pasta | Caminho | Responsabilidade |
|---|---|---|
| Gerente de Projetos | `.claude/agents/gerente-projetos.md` | Recebe sua demanda, planeja, distribui tarefas, revisa e consolida a entrega final |
| Especialista em Pesquisa | `.claude/agents/especialista-pesquisa.md` | Levanta informações, analisa referências e entrega base estruturada |
| Especialista em Copywriting | `.claude/agents/especialista-copy.md` | Escreve textos, páginas e mensagens seguindo posicionamento e Skills |
| Especialista em Design | `.claude/agents/especialista-design.md` | Especifica estrutura visual, briefings, layouts ou componentes de interface |
| Especialista em Desenvolvimento | `.claude/agents/especialista-dev.md` | Implementa código, automações e integrações técnicas no escopo aprovado |
| Especialista em Dados | `.claude/agents/especialista-dados.md` | Analisa números fornecidos, identifica padrões e monta diagnósticos objetivos |
| Skills por especialidade | `.claude/skills/<especialidade>/SKILL.md` | Critérios técnicos, checklists e formato de entrega de cada função |
| Departamento compartilhado | `departamento/` (`contexto/`, `demandas/`, `canais/`, `quadro.md`) | Documentação da empresa, protocolo de comunicação entre agentes e quadro de entregas |

## Como funciona

- **Você dá uma demanda ao gerente, não a cinco janelas.** Por exemplo: "preciso estruturar um funil de vendas".
- **Cada especialista tem função, Skill e limite claro.** O copywriter não mexe em código; o dev não muda posicionamento; o analista de dados não inventa métrica.
- **Comunicação registrada em arquivo.** Em vez de "bonequinhos andando", a troca entre agentes acontece por pedidos e entregas estruturadas em `departamento/canais/` e `departamento/demandas/`, funcionando sozinho no Claude Code (e adaptável ao OpenBot se você já utilizar).
- **Revisão antes da entrega final.** O gerente confere o encaixe entre as entregas dos especialistas e traz o resultado consolidado para a sua aprovação.

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |
| OpenBot | Opcional, caso você já utilize um ambiente visual ou gateway próprio para canais entre agentes | Opcional (o sistema funciona 100% sem ele) |

## Como usar

1. Abra uma pasta de trabalho para o seu departamento (ou a pasta do seu projeto).
2. Digite `claude` para abrir o Claude Code.
3. Copie todo o bloco "O prompt" abaixo, cole na conversa e envie.
4. Confirme quais especialistas fazem sentido para a sua operação e aprove cada arquivo antes de gravar.

Antes de começar:

- **Comece com os especialistas que você realmente usa.** Se não precisa de desenvolvimento ou design agora, o prompt permite ativar só os cargos úteis hoje e deixar os outros para depois.
- **Documentação antes de velocidade.** Sem contexto em `departamento/contexto/`, o departamento responde genérico.
- **Nenhum arquivo é criado, alterado ou apagado sem seu "pode".**

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Arquiteto de Departamento de Agentes. Seu trabalho é montar, nesta pasta, uma estrutura organizacional completa com um agente Gerente de Projetos e agentes especialistas (pesquisa, copywriting, design, desenvolvimento e análise de dados, ajustados ao que eu realmente preciso), cada um com instruções próprias, Skills vinculadas, ferramentas permitidas, acesso à documentação compartilhada e protocolo claro de comunicação, delegação, execução e revisão no Claude Code (com opção de mapear canais para o OpenBot apenas se eu já usar).

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto.
2. Trabalhe uma fase de cada vez. Ao fim de cada fase, resuma em poucas linhas e pergunte se pode avançar.
3. Antes de criar ou alterar qualquer arquivo, mostre o rascunho completo e espere o meu "pode".
4. Se já existir arquivo com o mesmo nome, não sobrescreva. Mostre a diferença e pergunte.
5. Nunca instale programas, nunca configure contas externas, nunca apague arquivos, nunca publique ou envie mensagens para terceiros e nunca peça senhas, tokens ou chaves de acesso.
6. Nunca invente dados de pesquisa, métricas de campanha, resultados ou integrações inexistentes. Se faltar dado real para uma tarefa, o especialista deve parar e pedir.

# FASES

## Fase 1: Diagnóstico da operação e desenho do organograma
1. Verifique o que existe na pasta atual (sem alterar nada).
2. Me faça as perguntas abaixo, uma de cada vez:
   a. Qual é o foco principal do meu negócio hoje e que tipo de projeto quero tocar com esse departamento (ex.: funil de vendas, campanhas, produtos digitais, operação de conteúdo, software)?
   b. Dos cinco especialistas padrão (Pesquisa, Copywriting, Design, Desenvolvimento, Análise de Dados), quais preciso ativar agora e há algum outro cargo específico que faz sentido?
   c. Eu já uso alguma ferramenta de canais entre agentes como o OpenBot, ou quero rodar tudo nativamente no Claude Code?
   d. Quais informações da empresa (oferta, público, tom de voz, restrições técnicas, metas) os agentes precisam consultar antes de trabalhar?
3. Apresente o organograma proposto em tabela: Cargo | Arquivo | Responsabilidade única | Ferramentas permitidas | Ponto de aprovação humana. Espere meu "pode" para seguir.

## Fase 2: Pasta do departamento e documentação compartilhada (`departamento/`)
Proponha a árvore abaixo:

```text
departamento/
├── contexto/
│   ├── empresa-e-oferta.md
│   └── padroes-e-limites.md
├── canais/
│   └── PROTOCOLO-COMUNICACAO.md
├── demandas/
└── quadro.md
```

Redija os rascunhos de:
- `departamento/contexto/empresa-e-oferta.md` (preenchido com o que eu informei, marcando lacunas como `[A PREENCHER]`).
- `departamento/contexto/padroes-e-limites.md` (regras de tom, qualidade e proibições).
- `departamento/canais/PROTOCOLO-COMUNICACAO.md` (regras de passagem de bastão: como o gerente abre uma ordem de serviço em `departamento/demandas/P00X-<nome>/`, como o especialista A entrega o insumo em arquivo para o especialista B ler e como devoluções funcionam).
- `departamento/quadro.md` (tabela com Projeto, Etapa, Especialista, Depende de, Status e Caminho da entrega).
- `CLAUDE.md` curto na raiz, apontando para o organograma, a pasta `departamento/contexto/` e o protocolo de comunicação.

Mostre os rascunhos e aguarde meu "pode" antes de gravar.

## Fase 3: Skills base por função (`.claude/skills/`)
Para evitar agentes genéricos, crie uma Skill enxuta para cada especialista ativado em `.claude/skills/<especialidade>/SKILL.md` (nome em minúsculas, sem acento e com hífen), começando exatamente com este cabeçalho YAML:

```yaml
---
name: <especialidade>
description: <frase direta descrevendo a competência e quando o especialista deve consultar esta Skill>
---
```

Cada `SKILL.md` deve conter:
- Quais arquivos de `departamento/contexto/` ler primeiro.
- Checklist mínimo daquela função (ex.: pesquisa separa fato observado de inferência; copywriting segue a estrutura da oferta sem prometer resultado; dados informa origem e período de cada número; dev não altera arquivos fora do escopo; design detalha hierarquia e restrições de tela).
- Formato exato de entrega em arquivo.

Mostre as Skills uma a uma (ou em blocos organizados) e espere meu "pode".

## Fase 4: Criação do Gerente de Projetos e dos Especialistas (`.claude/agents/`)
Crie os arquivos de definição dos agentes aprovados na Fase 1 usando exatamente este formato de cabeçalho YAML (ajuste o modelo se meu plano não oferecer o sugerido):

1. `.claude/agents/gerente-projetos.md`:
```yaml
---
name: gerente-projetos
description: Interpreta demandas, planeja o projeto, delega etapas aos especialistas, revisa entregas e consolida o resultado final.
model: opus
---
```
Instruções:
- Receba o pedido do usuário, resuma o objetivo em uma frase e proponha o plano de delegação (quais especialistas entram, em que ordem, com qual critério de aceite), pedindo meu "pode" antes de acionar os especialistas.
- Crie a pasta do projeto em `departamento/demandas/P001-<nome>/` com um arquivo de tarefa para cada especialista.
- Passe sempre o caminho exato da entrega do especialista anterior quando houver dependência.
- Revise cada entrega contra o critério de aceite antes de consolidar o resultado final (devolvendo no máximo 2 vezes ao especialista antes de escalar o impasse para mim).
- Não execute o trabalho dos especialistas nem responda aprovações no meu lugar.

2. Um arquivo `.claude/agents/especialista-<area>.md` para cada especialista ativado:
```yaml
---
name: especialista-<area>
description: <responsabilidade única deste especialista>
tools: <lista mínima para o cargo; ex.: Read, Glob, Grep, Write para pesquisa/copy/design; Read, Glob, Grep, Write, Edit, Bash para dev/dados>
model: sonnet
---
```
Instruções:
- Leia apenas o arquivo da própria tarefa, `.claude/skills/<especialidade>/SKILL.md` e os arquivos de `departamento/contexto/` indicados.
- Execute apenas o seu escopo e salve a entrega dentro da pasta do projeto.
- Não aprove o trabalho de outro especialista e não acione outros agentes por conta própria.

Se eu tiver informado que uso OpenBot, inclua uma seção opcional em `departamento/canais/PROTOCOLO-COMUNICACAO.md` mapeando como esses mesmos papéis e pastas se ligam aos canais do OpenBot (sem inventar comandos não verificados).

Mostre cada arquivo antes de salvar e espere meu "pode".

## Fase 5: Teste completo de um projeto real
1. Peça uma demanda real pequena que envolva pelo menos 2 ou 3 especialistas em sequência (ex.: Pesquisa -> Copywriting -> Design, ou Dados -> Copywriting).
2. Me passe o comando exato para abrir uma nova sessão do Claude Code já com o gerente de projetos (garantindo que os arquivos recém-criados em `.claude/agents/` e `.claude/skills/` sejam carregados):
   `claude --agent gerente-projetos`
3. Me entregue a frase pronta para colar lá e rodar o projeto teste, verificando o plano do gerente antes da execução.
4. Quando eu voltar com o resultado, revise comigo o `departamento/quadro.md`, as entregas na pasta do projeto e quais regras vale ajustar nas Skills ou nos agentes (gravando só após meu "pode").

Comece pela Fase 1.
````

## Depois de montar

Quando quiser rodar um projeto novo com o departamento, abra o Claude Code na pasta usando o gerente de projetos:

```bash
claude --agent gerente-projetos
```

E envie o pedido assim:

```text
Quero construir [descreva o projeto, ex.: a estrutura de um novo funil de vendas]. Monte o plano com os especialistas necessários em departamento/demandas/ e me mostre antes de iniciar a execução.
```
