# Delegação e briefing

O executor só sabe o que está no briefing. Escreva para alguém competente que acabou de chegar.

## Modelo de briefing

```markdown
# T01 · <tarefa em uma linha>

Você é <nome>. Faz só esta tarefa, do começo à entrega.

## Objetivo
<o resultado esperado e para que serve>

## Arquivos
- Ler: <caminhos completos>
- Escrever só em: <pasta ou arquivo>

## O que já foi decidido
<decisões do usuário, com as palavras dele>

## Passos
1. ...

## Limites
- Não mexa em <...>. Não publique, não envie, não apague, não instale nada.
- Se faltar informação, pare e explique. Não adivinhe.

## Pronto quando
<critério que dá para conferir: arquivo existe, teste passa, medida X>

## Entrega
Salve em orquestracao/entregas/T01.md: o que mudou, onde, o que você conferiu e o que NÃO foi testado.
Escreva na tela "T01 PRONTA" ou "T01 BLOQUEADA: motivo" e pare.
```

## Como escolher o modelo

- Erro fácil de ver e barato de refazer: comece pelo modelo mais leve.
- Erro caro, criação ou decisão: use o mais forte.
- Esforço alto só onde faz diferença. Ele custa mais e nem sempre entrega mais.
- Para comparar modelos, dê o mesmo briefing e anote tempo, consumo e resultado.

## Aviso de conclusão

Descubra o seu endereço com `cmux identify` e inclua no briefing os dois comandos que o executor roda ao terminar:

```bash
cmux send --surface surface:SEU_NUMERO "T01 pronta. Entrega em orquestracao/entregas/T01.md"
cmux send-key --surface surface:SEU_NUMERO enter
```

Se o envio for recusado, ele não força: usa `cmux notify`.

## Passar uma tarefa para outro agente

1. Pare o primeiro em um ponto limpo e confirme na tela que ele parou.
2. Veja no disco o que já existe. Não confie só no que ele disse.
3. Escreva a passagem: o que está pronto, o que falta, o que não deve ser refeito e as armadilhas conhecidas.
4. Só então abra o novo dono e atualize `ativos.md`.

Isso também serve para quando um agente atinge o limite de uso: o trabalho continua em outro, a partir dos arquivos.

## Fila de tarefas

Tarefa que depende de outra espera. Deixe o terminal aberto e pausado, com o briefing pronto, e envie a instrução quando a anterior for aceita. Marque como pausada em `ativos.md`.

## Pedido de mudança do usuário

- Meça ou olhe antes de repassar. "Está lento no começo" vira "a voz só entra em 0,46 s".
- Diga o que muda e o que continua igual.
- Se o pedido vale para as próximas tarefas, escreva em `regras.md`.
