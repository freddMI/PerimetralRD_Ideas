#!/usr/bin/env python3
"""Hook PreToolUse: pide confirmación humana antes de pulsar "Post" en Skool.

Se registra sobre mcp__plugin_playwright_playwright__browser_click. Si el clic apunta
al botón de publicar, devuelve permissionDecision="ask" para que Freddy confirme
cada publicación, sin depender de que el modelo se acuerde.
"""
import json
import re
import sys

try:
    datos = json.load(sys.stdin)
except Exception:
    sys.exit(0)

entrada = datos.get("tool_input") or {}
texto = f"{entrada.get('target', '')} {entrada.get('element', '')}"

if re.search(r"\bpost\b|\bpublicar\b", texto, re.IGNORECASE):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": "Esto publica en Skool y es visible para toda la comunidad. Confirma solo si revisaste el texto y la categoría.",
        }
    }))
sys.exit(0)
