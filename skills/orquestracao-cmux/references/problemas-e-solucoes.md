# Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| O agente abriu e não começou | A instrução foi engolida por outra opção do comando, ou há uma pergunta aberta | Leia a tela. Sem pergunta, envie a instrução por mensagem. Com pergunta, avise o usuário |
| Parece travado | Terminou e espera ordem, ou só está lento | Veja o fim da tela, o processo e a hora do último arquivo antes de dizer que travou |
| Não lê as mensagens | Está preso em um comando longo | No Claude Code, `ctrl+b` manda o comando para segundo plano |
| O cmux recusa o envio | Alguém digitando, pergunta aberta ou só a sugestão cinza | Leia a tela. `--force` só com o campo vazio |
| O limite de uso acabou | Plano do provedor | Não compre crédito. Faça a passagem para outro modelo ou espere a volta do limite |
| Troquei o modelo e nada mudou | A troca só vale a partir da próxima rodada | Confirme no rodapé do programa |
| Toda sessão nova abre no modelo errado | O comando `/model` pode gravar o padrão | Prefira escolher na abertura, com `--model` |
| Dois agentes no mesmo arquivo | A tarefa mudou de dono sem o primeiro parar | Pare um na hora e compare as versões |
| A máquina ficou lenta | Vários trabalhos pesados ao mesmo tempo | Use `scripts/fila.py` |
| O relatório não bate com a realidade | Duas listas de quem está ativo | Mantenha só `ativos.md` |
| Os endereços pararam de funcionar | O cmux reiniciou | Rode `cmux tree --all` e refaça a lista |
| Fechei o terminal e o processo caiu | O comando rodava dentro dele | Antes de fechar, espere o ponto de parada |
