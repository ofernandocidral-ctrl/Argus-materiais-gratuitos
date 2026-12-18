# Skill de orquestração no cmux: coordene vários agentes de IA ao mesmo tempo

Versão 1.0 · 18/12/2026 · Argus Company

Esta é uma versão aberta da skill que eu uso todo dia para coordenar agentes de IA em terminais lado a lado. Depois de instalar, você fala com um agente só. Ele planeja, abre os outros terminais, entrega um briefing para cada um, acompanha e traz para você o que precisa de decisão.

## O que ela faz

| Você pede | Ela faz |
|---|---|
| "Divide essa demanda entre agentes" | Monta o plano, escolhe o modelo de cada tarefa e abre um terminal para cada uma |
| "FR" | Mostra uma tabela com quem está fazendo o quê, a porcentagem e o que espera por você |
| "Quem está travado?" | Lê as telas, confere os arquivos e destrava o que puder |
| "O limite desse acabou, passa para outro" | Escreve a passagem e outro agente continua de onde parou |
| "Minha máquina está lenta" | Põe os trabalhos pesados em fila, um por vez |

## O que você precisa ter

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| Claude Code | Obrigatório. Exige um plano pago do Claude ou uma conta do Console | [Guia oficial](https://code.claude.com/docs/en/setup) |
| cmux | Obrigatório. Gratuito, só para macOS | [Guia oficial](https://cmux.com/docs/getting-started) |
| Codex e Antigravity | Opcionais, para delegar também a outros modelos | [Codex](https://developers.openai.com/codex/cli) · [Antigravity](https://antigravity.google/docs/cli/headless) |

## Como instalar

**Jeito mais fácil:** abra o Claude Code e cole isto.

```text
Instale para mim a skill "orquestracao-cmux", que está na pasta skills/orquestracao-cmux do repositório público https://github.com/ofernandocidral-ctrl/Argus-materiais-gratuitos

1. Baixe o repositório em uma pasta temporária.
2. Leia todos os arquivos da skill, inclusive scripts/fila.py, e me diga em poucas linhas o que ela faz e se algo merece atenção.
3. Se já existir ~/.claude/skills/orquestracao-cmux, não sobrescreva: me mostre a diferença e pergunte.
4. Espere o meu "pode" e só então copie a pasta para ~/.claude/skills/orquestracao-cmux.
5. Confira se o cmux está instalado com cmux --version e me diga o que falta.
```

**Pelo terminal:**

```bash
git clone --depth 1 https://github.com/ofernandocidral-ctrl/Argus-materiais-gratuitos.git ~/Downloads/argus-materiais
mkdir -p ~/.claude/skills
cp -Rn ~/Downloads/argus-materiais/skills/orquestracao-cmux ~/.claude/skills/
```

Depois, abra uma sessão nova do Claude Code dentro do cmux.

## Como usar

Entre na pasta do seu projeto e comece assim:

```text
Use a skill orquestracao-cmux e assuma o papel de orquestrador. Preciso de [resultado], para [objetivo], até [data]. Me mostre o plano, com quem faz cada tarefa e em qual modelo, antes de abrir qualquer terminal.
```

Durante o trabalho, peça "FR" sempre que quiser ver o andamento.

## Antes de começar

- **Comece com dois agentes.** Cada terminal aberto consome do seu limite. O ganho vem de usar o modelo certo em cada tarefa, e não de abrir muitos.
- **As permissões são suas.** Cada terminal pode pedir autorização. Leia antes de aceitar.
- **Nada sai sem você.** A skill manda o orquestrador pedir o seu ok antes de publicar, gastar, enviar ou apagar.
- **Adapte.** Escreva as suas regras em `orquestracao/regras.md`. É ali que ela fica com a sua cara.

## Quer ver o que tem dentro?

A skill inteira está aberta em [skills/orquestracao-cmux](../skills/orquestracao-cmux). São instruções em Markdown e um script curto em Python.

Feito por Fernando Cidral · Instagram [@fernandocidral2](https://instagram.com/fernandocidral2)
