#!/usr/bin/env python3
"""Hook PreToolUse: bloquea que Claude lea o modifique el archivo .env (claves API).

Los scripts del proyecto siguen leyendo .env por dentro; esto solo impide que Claude
lo abra con Read, Edit, Write, Grep o comandos de Bash. Permite .env.example.
"""
import json
import re
import sys

try:
    datos = json.load(sys.stdin)
except Exception:
    sys.exit(0)

herramienta = datos.get("tool_name", "")
entrada = datos.get("tool_input") or {}

# ".env" como nombre de archivo, no parte de otro (.envrc, .env.example, foo.environment).
PATRON = re.compile(r"(?<![\w.-])(?:[\w./~-]*/)?\.env(?![\w.-])")

if herramienta == "Bash":
    objetivo = entrada.get("command", "")
else:
    objetivo = " ".join(str(entrada.get(k, "")) for k in ("file_path", "path", "glob"))

if PATRON.search(objetivo):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "El archivo .env contiene claves y no se abre desde Claude. Usa los scripts del proyecto, que leen la clave por dentro, o pídele a Freddy que lo edite él.",
        }
    }))
sys.exit(0)
