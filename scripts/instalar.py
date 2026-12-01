#!/usr/bin/env python3
"""Instala las skills de diseño en los agentes de esta máquina, enlazadas a este repo.

    python3 scripts/instalar.py            # muestra qué haría, sin tocar nada
    python3 scripts/instalar.py --aplicar  # enlaza las skills

Enlaza cada skill (no la copia), así un `git pull` del repo actualiza a todos los agentes.
No pisa nada: si un agente ya tiene una skill con el mismo nombre instalada de otra forma, la avisa
y la deja como está. Funciona en Linux, macOS y Windows (en Windows usa enlaces de carpeta que no
piden permisos de administrador).
"""
import json, platform, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
WINDOWS = platform.system() == "Windows"

# Qué carpeta de skills lee cada agente, si está instalado.
AGENTES = {
    "Claude Code": (HOME / ".claude", [HOME / ".claude" / "skills"]),
    "Codex": (HOME / ".codex", [HOME / ".agents" / "skills"]),
    "Grok": (HOME / ".grok", [HOME / ".agents" / "skills"]),
    "Gemini / Antigravity": (HOME / ".gemini", [HOME / ".agents" / "skills", HOME / ".gemini" / "config" / "skills"]),
}


def enlazar(link: Path, destino: Path):
    link.parent.mkdir(parents=True, exist_ok=True)
    if WINDOWS:
        import _winapi
        _winapi.CreateJunction(str(destino), str(link))
    else:
        link.symlink_to(destino, target_is_directory=True)


def apunta_a(link: Path, destino: Path) -> bool:
    try:
        return link.exists() and link.resolve() == destino.resolve()
    except OSError:
        return False


def main():
    aplicar = "--aplicar" in sys.argv[1:]

    # Las que no tienen licencia para redistribuir no vienen en el repo: se bajan de su fuente.
    fuentes = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    faltan = [n for n, f in fuentes.items() if f.get("redistribuir") is False and not (ROOT / "skills" / n / "SKILL.md").exists()]
    if faltan:
        if aplicar:
            print(f"Bajando de su fuente: {', '.join(faltan)}", flush=True)
            subprocess.run([sys.executable, str(ROOT / "scripts" / "sync.py"), *faltan], check=False)
        else:
            print(f"Con --aplicar se bajan de su fuente: {', '.join(faltan)}")

    skills = sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())
    agentes = [n for n, (casa, _) in AGENTES.items() if casa.exists()]
    print(f"Skills: {len(skills)}\nAgentes encontrados: {', '.join(agentes) or 'ninguno'}\n")
    if not agentes:
        sys.exit("No encontré ningún agente instalado (~/.claude, ~/.codex, ~/.grok, ~/.gemini).")

    carpetas = sorted({c for n in agentes for c in AGENTES[n][1]}, key=str)
    for base in carpetas:
        nuevas, ya, otras = [], [], []
        for nombre in skills:
            link, destino = base / nombre, ROOT / "skills" / nombre
            if apunta_a(link, destino):
                ya.append(nombre)
            elif link.exists() or link.is_symlink():
                otras.append(nombre)
            else:
                nuevas.append(nombre)
                if aplicar:
                    enlazar(link, destino)
        print(f"{base}: {len(nuevas)} nuevas, {len(ya)} ya enlazadas")
        if otras:
            print(f"  ya instaladas de otra forma, no se tocan: {', '.join(otras)}")

    print("\n" + ("Listo. Reiniciá el agente para que las vea." if aplicar else "Nada cambió. Para instalar: python3 scripts/instalar.py --aplicar"))


if __name__ == "__main__":
    main()
