#!/usr/bin/env python3
"""Fila de trabalho pesado: um comando por vez, entre todos os agentes.

Uso:
  python3 fila.py "Ana" "render do vídeo" -- comando arg1 arg2
  python3 fila.py --ver        mostra quem está com a vez

Espera a vez, roda o comando e libera a fila ao terminar ou se cair.
Estado e histórico ficam em ~/.fila-agentes (mude com a variável FILA_DIR).
Funciona em macOS e Linux. Não precisa instalar nada.
"""
import fcntl
import os
import signal
import subprocess
import sys
import time

PASTA = os.environ.get("FILA_DIR") or os.path.expanduser("~/.fila-agentes")
TRAVA = os.path.join(PASTA, "trava")
AGORA = os.path.join(PASTA, "agora.txt")
HISTORICO = os.path.join(PASTA, "historico.log")


def registra(texto):
    with open(HISTORICO, "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + texto + "\n")


def ver():
    with open(TRAVA, "a") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            print("livre")
        except BlockingIOError:
            with open(AGORA, encoding="utf-8") as a:
                print("ocupada:", a.read().strip())


def main():
    os.makedirs(PASTA, exist_ok=True)
    if sys.argv[1:] == ["--ver"]:
        return ver()
    if len(sys.argv) < 5 or sys.argv[3] != "--":
        sys.exit(__doc__)
    quem, tarefa, comando = sys.argv[1], sys.argv[2], sys.argv[4:]
    registra(f"ESPERA {quem}: {tarefa}")
    with open(TRAVA, "a") as trava:
        fcntl.flock(trava, fcntl.LOCK_EX)
        with open(AGORA, "w", encoding="utf-8") as a:
            a.write(f"{quem}: {tarefa} (desde {time.strftime('%H:%M')})")
        registra(f"INICIO {quem}: {tarefa}")
        inicio = time.time()
        try:
            processo = subprocess.Popen(["nice", "-n", "10"] + comando, start_new_session=True)
        except OSError as erro:
            registra(f"FIM {quem}: {tarefa} (não iniciou: {erro})")
            sys.exit(f"não consegui iniciar: {erro}")

        def encerra(_sinal, _quadro):
            try:
                os.killpg(processo.pid, signal.SIGTERM)
            except (ProcessLookupError, PermissionError):
                pass

        for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
            signal.signal(s, encerra)
        saida = processo.wait()
        registra(f"FIM {quem}: {tarefa} ({time.time() - inicio:.0f}s, saída {saida})")
    sys.exit(saida if saida >= 0 else 1)


if __name__ == "__main__":
    main()
