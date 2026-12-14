#!/usr/bin/env python3
"""Odpala polecenie jako w pelni odlaczony proces (wlasna sesja i grupa),
zeby nie zginal razem z sesja agenta. Uzycie: odlacz.py <log> <cmd...>"""
import os, sys
log = sys.argv[1]; cmd = sys.argv[2:]
if os.fork(): os._exit(0)          # rodzic odchodzi
os.setsid()                         # nowa sesja, odlaczony od terminala
if os.fork(): os._exit(0)           # nie jest liderem sesji
f = os.open(log, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
os.dup2(f, 1); os.dup2(f, 2)
os.dup2(os.open(os.devnull, os.O_RDONLY), 0)
os.chdir(os.path.expanduser("~/bialka-env/chagas"))
os.execv(cmd[0], cmd)
