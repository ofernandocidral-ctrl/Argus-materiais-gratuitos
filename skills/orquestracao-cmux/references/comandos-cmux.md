# Comandos do cmux

Testados na versão 0.65. Se algum falhar, consulte `cmux <comando> --help`.

Cada terminal tem dois endereços: `workspace:N` (o item na barra lateral) e `surface:N` (o terminal dentro dele). Os números podem ser diferentes entre si e mudam se o cmux reiniciar.

## Listar

```bash
cmux tree --all      # tudo o que está aberto
cmux identify        # o seu próprio endereço, no campo caller
```

## Abrir um agente

```bash
cmux new-workspace --name "Ana · página de vendas" --description "Sonnet, etapa 1" \
  --cwd "$PWD" --focus false \
  --command "claude 'Leia orquestracao/briefings/T01.md e execute.' --model sonnet"
```

- `--focus false` mantém o usuário na tela em que ele está.
- No Claude Code, ponha a instrução antes de `--add-dir`. Essa opção aceita vários caminhos e pode engolir o texto que vem depois.
- Codex: `--command "codex 'Leia orquestracao/briefings/T02.md e execute.'"`
- Antigravity: `--command "agy -i 'Leia orquestracao/briefings/T03.md e execute.'"`
- Para deixar um agente pronto e pausado, abra sem a instrução e envie depois.
- Em pasta nova, o agente pergunta se pode confiar nela. Quem responde é o usuário.

## Ler a tela

```bash
cmux read-screen --surface surface:N
cmux read-screen --surface surface:N --scrollback --lines 150
```

## Enviar uma mensagem

Texto e Enter são duas chamadas, com uma pausa curta entre elas:

```bash
cmux send --surface surface:N "Sua mensagem em uma linha."
sleep 1
cmux send-key --surface surface:N enter
```

O cmux recusa o envio quando há uma pergunta aberta ou texto no campo. Leia a tela antes de decidir:

- **Texto do usuário ou pergunta aberta:** não envie. Espere ou avise o usuário.
- **Só a sugestão cinza do programa, com o campo vazio:** `--force` é aceitável.

## Renomear, avisar e fechar

```bash
cmux rename-workspace --workspace workspace:N "Ana · página de vendas, etapa 2"
cmux notify --title "T01 pronta" --body "Entrega em orquestracao/entregas/T01.md"
cmux close-workspace --workspace workspace:N
```

Antes de fechar, leia a tela: um comando em execução dentro do terminal cai junto. Se houver trabalho longo, espere um ponto de parada limpo.
