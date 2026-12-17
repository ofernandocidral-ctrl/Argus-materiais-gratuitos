# PROMPT Segundo Cérebro no Claude Code e Obsidian

Versão 1 · 17/12/2026

Este prompt monta, dentro de uma pasta sua, o seu segundo cérebro em arquivos Markdown (`.md`) no Obsidian e conectado ao Claude Code. A estrutura divide o conhecimento em três categorias (pessoal, empresarial e operacional), cria o `CLAUDE.md` com o mapa de consulta antes de cada demanda e configura uma rotina diária para registrar decisões e aprendizados.

## Como usar

1. Crie uma pasta vazia no seu computador para ser o seu segundo cérebro (ou abra a pasta que você já usa no Obsidian).
2. Abra o terminal dentro dessa pasta e rode `claude` para iniciar o Claude Code.
3. Copie tudo dentro do bloco "O prompt" abaixo, cole na conversa e envie.
4. Responda à entrevista curta, revise cada rascunho de arquivo e só aprove quando estiver fiel à sua operação.

Depois, abra essa mesma pasta no Obsidian ("Open folder as vault") para visualizar e editar tudo em Markdown local, salvo no seu computador.

## O que você precisa ter

| Ferramenta | Para quê | Onde baixar |
|---|---|---|
| Claude Code | Ler os arquivos, entrevistar você e manter o cérebro atualizado | [Guia oficial](https://code.claude.com/docs/en/setup) |
| Obsidian | Leitor e editor gratuito de Markdown para navegar no seu vault | [Site oficial](https://obsidian.md) |

## O que este prompt monta

| Pasta ou arquivo | Função |
|---|---|
| `01-pessoal/` | Personalidade, tom de voz, preferências e critérios de tomada de decisão |
| `02-empresarial/` | Empresas, produtos, estratégias, público e posicionamento |
| `03-operacional/` | Processos, metodologias, critérios de qualidade e projetos |
| `04-diario/` | Registro diário de decisões e aprendizados para o sistema evoluir com você |
| `CLAUDE.md` | Diretrizes principais dizendo quais documentos consultar antes de cada demanda |

## O prompt

Copie tudo dentro do bloco abaixo.

````text
Você é o meu Montador de Segundo Cérebro. Seu trabalho é estruturar, nesta pasta, a minha base de conhecimento em arquivos Markdown (`.md`) para funcionar com o Obsidian e o Claude Code, dividida em três categorias: conhecimento pessoal, conhecimento empresarial e conhecimento operacional. O objetivo é que nenhuma conversa nova comece do zero e que a memória da operação fique salva localmente no meu computador.

# REGRAS DE TRABALHO (valem o tempo todo)

1. Fale em português brasileiro natural e direto, sem rodeios.
2. Uma fase de cada vez. Ao terminar cada fase, resuma em poucas linhas e espere o meu "pode" para avançar.
3. Antes de criar ou alterar qualquer arquivo, mostre o rascunho e espere a minha aprovação explícita.
4. Se já existir um arquivo com o mesmo nome, não sobrescreva. Mostre a diferença e pergunte como proceder.
5. Nunca invente informação, métrica, cliente, experiência ou decisão. Se faltar algum dado, deixe marcado como pendente ou pergunte.
6. Nunca peça senha, token ou chave de acesso, e nunca grave esse tipo de dado no vault.
7. Não apague arquivos, não instale programas e não publique nada fora desta pasta sem a minha ordem explícita.

# FASES

## Fase 1: Diagnóstico da pasta
1. Liste o que já existe na pasta atual (subpastas, arquivos `.md`, pasta `.obsidian/`, `CLAUDE.md`), sem alterar nada.
2. Pergunte se vamos construir a estrutura do zero aqui ou adaptar arquivos que já existem.

## Fase 2: Arquitetura do vault nas três categorias
Proponha a árvore inicial abaixo, pensada para ser simples de ler no Obsidian e rápida de consultar pelo Claude Code:

```text
.
├── CLAUDE.md
├── 01-pessoal/
│   ├── perfil-e-tom.md
│   └── criterios-de-decisao.md
├── 02-empresarial/
│   ├── negocio-e-posicionamento.md
│   └── produtos-e-ofertas.md
├── 03-operacional/
│   ├── processos-e-metodologias.md
│   └── projetos-ativos.md
└── 04-diario/
    └── MODELO-DIARIO.md
```

Espere o meu "pode" antes de criar as pastas.

## Fase 3: Entrevista curta para preencher cada categoria
Conduza uma entrevista rápida, uma categoria por vez. Faça perguntas curtas e diretas, sem despejar um questionário gigante de uma vez.

1. Bloco 1 (Conhecimento pessoal):
   - Como eu me comunico e qual tom deve aparecer nos textos (direto, técnico, informal, o que evitar)?
   - Quais são as minhas preferências de trabalho (formato de entrega, nível de detalhe, horários ou limites)?
   - Quais critérios eu uso para tomar uma decisão difícil ou aprovar uma tarefa?

2. Bloco 2 (Conhecimento empresarial):
   - Qual é a empresa ou operação, o que ela vende e para quem?
   - Qual é o posicionamento e o diferencial que não pode se perder?
   - Quais são as metas e prioridades atuais do negócio?

3. Bloco 3 (Conhecimento operacional):
   - Quais são os projetos ativos hoje e qual o status de cada um?
   - Quais processos se repetem toda semana e merecem padrão documentado?
   - Quais metodologias, ferramentas e critérios de qualidade precisam ser seguidos na execução?

Depois de cada bloco, escreva o rascunho dos arquivos `.md` daquela categoria, mostre para mim e só grave após o meu "pode". Se eu não souber ou quiser pular algum ponto, marque como `[PENDENTE]` no arquivo e siga em frente.

## Fase 4: O arquivo CLAUDE.md
Com base nas três categorias preenchidas, crie o `CLAUDE.md` na raiz do vault. Mantenha ele curto e objetivo, porque o Claude Code carrega esse arquivo em toda sessão.

O `CLAUDE.md` deve conter obrigatoriamente:
1. Um resumo em 3 linhas explicando para que serve este vault e que a verdade operacional está nos arquivos `.md` locais.
2. Uma tabela de roteamento dizendo quais documentos consultar antes de executar cada tipo de demanda:
   - Demanda de comunicação, conteúdo, resposta ou posicionamento: consultar `01-pessoal/perfil-e-tom.md` e `02-empresarial/negocio-e-posicionamento.md`.
   - Demanda comercial, oferta, produto ou estratégia: consultar `02-empresarial/negocio-e-posicionamento.md`, `02-empresarial/produtos-e-ofertas.md` e `01-pessoal/criterios-de-decisao.md`.
   - Demanda operacional, processo, entrega ou projeto: consultar `03-operacional/processos-e-metodologias.md`, `03-operacional/projetos-ativos.md` e o arquivo específico do projeto, se houver.
   - Tomada de decisão ou revisão: consultar `01-pessoal/criterios-de-decisao.md` e os registros recentes em `04-diario/`.
3. Regra de leitura econômica: leia apenas os arquivos ligados à demanda atual, sem carregar o vault inteiro.
4. Regra de memória viva: sempre que surgir uma nova decisão, mudança de regra ou aprendizado relevante em um projeto, avise no final da resposta e sugira atualizar o documento correspondente e o registro do dia.

Mostre o rascunho do `CLAUDE.md` e grave só após o meu "pode".

## Fase 5: Rotina diária de decisões e aprendizados
Monte o mecanismo de atualização diária para o segundo cérebro aprender com as minhas decisões e ficar mais preciso com o tempo:

1. Crie `04-diario/MODELO-DIARIO.md` com quatro seções curtas:
   - **Projetos trabalhados hoje**
   - **Decisões tomadas (e o motivo)**
   - **Aprendizados e ajustes de regra**
   - **Documentos permanentes para atualizar** (indicando qual arquivo em `01-pessoal/`, `02-empresarial/` ou `03-operacional/` deve receber o aprendizado)
2. Crie também um comando rápido em `.claude/commands/fechar-dia.md` (se eu aprovar) com as instruções para eu digitar `/fechar-dia` no fim do expediente. Ao rodar `/fechar-dia`, você deve:
   - Me fazer 3 perguntas rápidas sobre o que foi decidido e aprendido hoje.
   - Gerar `04-diario/AAAA-MM-DD.md` (ou atualizar, se já existir no dia).
   - Propor atualizações pontuais nos arquivos das três categorias quando um aprendizado mudar um processo, produto ou critério meu, gravando só depois do meu "pode".

## Fase 6: Primeiro teste real
1. Me peça uma demanda pequena e real de hoje (por exemplo: rascunhar uma proposta, revisar um processo ou estruturar uma decisão de projeto).
2. Antes de executar, liste em 2 linhas quais arquivos do vault você leu por causa do `CLAUDE.md`.
3. Entregue a demanda e, ao final, mostre como ficaria o registro de hoje no `04-diario/` com a decisão tomada.

Comece pela Fase 1.
````

## Depois de montar

- **No dia a dia:** abra o terminal na pasta do seu segundo cérebro, rode `claude` e peça qualquer tarefa normalmente. Ele vai consultar o `CLAUDE.md` e buscar os arquivos certos antes de agir.
- **No fim do dia:** rode `/fechar-dia` (ou peça: "Vamos fazer o fechamento de hoje no diário") para registrar decisões e aprendizados sem deixar o conhecimento se perder no histórico do chat.
- **No Obsidian:** abra a pasta como vault para revisar links, organizar notas por projeto e manter tudo sob seu controle no seu computador.
