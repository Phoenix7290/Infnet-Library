#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
CODE_DIR="$ROOT_DIR/public/code-index/2026"
NOTEBOOKS_DIR="$ROOT_DIR/public/notebooks/2026"
NB_IMG_DIR="$ROOT_DIR/public/demos/2026/notebooks"

DOCS_EDA_DIR="/home/ryanslx/Documents/Infnet/26E3-26E4/Estatística Aplicada e Análise Exploratória de Dados"
LOCAL_MEDSYNC="/home/ryanslx/code/medsync-api"
LOCAL_MP="/home/ryanslx/code/modelagem-preditiva"
LOCAL_PENTEST="/home/ryanslx/code/pentest-web"
LOCAL_PB_AGENTES="/home/ryanslx/code/Caua_Guilherme_Gustavo_Marcos"

CLEAN_TMP=0
if [ -n "${REPOS_2026_DIR:-}" ] && [ -d "$REPOS_2026_DIR" ]; then
  REPOS_DIR="$REPOS_2026_DIR"
elif [ -d "/tmp/infnet-2026-repos/Algoritmo" ]; then
  REPOS_DIR="/tmp/infnet-2026-repos"
else
  REPOS_DIR="$(mktemp -d "${TMPDIR:-/tmp}/infnet-2026-repos.XXXXXX")"
  CLEAN_TMP=1
  trap '[ "$CLEAN_TMP" -eq 1 ] && rm -rf "$REPOS_DIR"' EXIT
  for r in Algoritmo Algoritmo-AT Linux-AT TP-Algoritmos_Dados AT-Algoritmos_Dados TP-Linux_Redes Ciencia-da-Computacao Desenvolvimento_Seguro-TP; do
    git clone --quiet --depth 1 "https://github.com/Phoenix7290/$r.git" "$REPOS_DIR/$r"
  done
fi

mkdir -p "$CODE_DIR" "$NOTEBOOKS_DIR" "$NB_IMG_DIR"

export REPOS_DIR CODE_DIR NOTEBOOKS_DIR NB_IMG_DIR DOCS_EDA_DIR LOCAL_MEDSYNC LOCAL_MP LOCAL_PENTEST LOCAL_PB_AGENTES

echo "=== [1/2] Generating sanitized 2026 code indexes ==="
python3 - << 'PY'
import json
import os
import re
from pathlib import Path

REPOS = Path(os.environ["REPOS_DIR"])
CODE_DIR = Path(os.environ["CODE_DIR"])
LOCAL_MEDSYNC = Path(os.environ["LOCAL_MEDSYNC"])
LOCAL_MP = Path(os.environ["LOCAL_MP"])
LOCAL_PENTEST = Path(os.environ["LOCAL_PENTEST"])
LOCAL_PB = Path(os.environ["LOCAL_PB_AGENTES"])

BLOCKED_NAMES = {
    ".env",
    ".env.local",
    ".env.secrets",
    "instructions.md",
    "enunciados.txt",
    "ca-certificate",
    "pdf.txt",
    "agents.md",
    "red_team_briefs.md",
    "roteiro_video_defesa_5min.md",
    "jwt_tokens_analisados.txt",
}

BLOCKED_EXTS = {
    ".db", ".sqlite", ".sqlite3", ".joblib", ".pkl", ".mp4", ".zip", ".pdf",
    ".pem", ".key", ".pfx", ".p12", ".png", ".jpg", ".jpeg", ".webp", ".gif",
    ".pyc", ".o", ".bin", ".exe",
}

SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache",
    ".pentest-notes", "dist", "build", "images", "Screenshots", "evidencias",
    "marcos_ryan_DR4_TP2", "marcos_ryan_DR4_TP3",
}

SECRET_PATTERNS = [
    (re.compile(r'AIza[0-9A-Za-z\-_]{30,}'), '<REDACTED_GOOGLE_KEY>'),
    (re.compile(r'sk-[0-9A-Za-z\-_]{20,}'), '<REDACTED_API_KEY>'),
    (re.compile(r'gsk_[0-9A-Za-z]{20,}'), '<REDACTED_GROQ_KEY>'),
    (re.compile(r'ghp_[0-9A-Za-z]{30,}'), '<REDACTED_GH_TOKEN>'),
    (re.compile(r'Bearer\s+[A-Za-z0-9\-_]{20,}\.[A-Za-z0-9\-_]{20,}\.[A-Za-z0-9\-_]{10,}'), 'Bearer <REDACTED_JWT>'),
    (re.compile(r'eyJ[A-Za-z0-9\-_]{15,}\.eyJ[A-Za-z0-9\-_]{15,}\.[A-Za-z0-9\-_]{10,}'), '<REDACTED_JWT>'),
]

def sanitize(txt: str, max_chars: int = 11000) -> str:
    txt = txt.replace("\r\n", "\n").strip()
    for pat, repl in SECRET_PATTERNS:
        txt = pat.sub(repl, txt)
    if len(txt) > max_chars:
        txt = txt[:max_chars] + "\n\n# ... truncated for browser viewer ..."
    return txt

def is_allowed_file(p: Path) -> bool:
    name_l = p.name.lower()
    if name_l in BLOCKED_NAMES or name_l.startswith(".env"):
        return False
    if p.suffix.lower() in BLOCKED_EXTS:
        return False
    return p.is_file()

def read_clean(p: Path, max_chars: int = 11000) -> str:
    return sanitize(p.read_text(errors="replace"), max_chars=max_chars)

def walk_filtered(base: Path, exts: tuple[str, ...], limit: int = 18, extra_names: set[str] | None = None, skip_dirs: set[str] | None = None) -> dict[str, str]:
    if not base.is_dir():
        return {}
    skip = SKIP_DIRS | (skip_dirs or set())
    extras = extra_names or {"Dockerfile", "compose.yml", "compose.yaml", "requirements.txt", "Makefile"}
    items = {}
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in skip and not d.startswith("."))
        for fn in sorted(files):
            p = Path(root) / fn
            if not is_allowed_file(p):
                continue
            if p.suffix.lower() in exts or fn in extras:
                rel = str(p.relative_to(base))
                items[rel] = read_clean(p)
                if len(items) >= limit:
                    return items
    return items

def collect_files(base: Path, rel_paths: list[str]) -> dict[str, str]:
    out = {}
    for rel in rel_paths:
        p = base / rel
        if is_allowed_file(p):
            out[rel] = read_clean(p)
    return out

def save_index(name: str, data: dict):
    clean = {k: v for k, v in data.items() if v}
    out_path = CODE_DIR / f"{name}.json"
    out_path.write_text(json.dumps(clean, ensure_ascii=False))
    total_files = sum(len(v) for v in clean.values())
    print(f"  wrote {out_path.name}: {len(clean)} sections, {total_files} files, {out_path.stat().st_size} bytes")

# 1. Algoritmo (TP1, TP2, TP3)
alg_tp = REPOS / "Algoritmo"
save_index("algoritmo-tp", {
    "overview": collect_files(alg_tp, ["README.md", "TP1/01.py", "TP2/01.py"]),
    "tp1": walk_filtered(alg_tp / "TP1", (".py", ".md"), limit=12),
    "tp2": walk_filtered(alg_tp / "TP2", (".py", ".md"), limit=14),
    "tp3": walk_filtered(alg_tp / "TP3", (".py", ".md"), limit=14),
})

# 2. Algoritmo-AT
alg_at = REPOS / "Algoritmo-AT"
save_index("algoritmo-at", {
    "overview": walk_filtered(alg_at, (".py", ".md"), limit=12),
})

# 3. Linux-AT (SO com Linux e Python)
linux_at = REPOS / "Linux-AT"
save_index("linux-so", {
    "overview": collect_files(linux_at, ["README.md", "monte_carlo.py", "Dockerfile", "compose.yml"]),
})

# 4. TP-Algoritmos_Dados
tp_ad = REPOS / "TP-Algoritmos_Dados"
save_index("algoritmos-avancados-tp", {
    "overview": collect_files(tp_ad, ["README.md", "TP1/binary_heap.py"]),
    "tp1": walk_filtered(tp_ad / "TP1", (".py", ".md"), limit=14),
    "tp2": walk_filtered(tp_ad / "TP2", (".py", ".md"), limit=14),
    "tp3": walk_filtered(tp_ad / "TP3", (".py", ".md"), limit=14),
})

# 5. AT-Algoritmos_Dados
at_ad = REPOS / "AT-Algoritmos_Dados"
save_index("algoritmos-avancados-at", {
    "overview": walk_filtered(at_ad, (".py", ".md"), limit=12),
})

# 6. TP-Linux_Redes
lr = REPOS / "TP-Linux_Redes"
save_index("linux-redes", {
    "overview": collect_files(lr, ["README.md"]),
    "tp1": walk_filtered(lr / "TP1", (".md", ".py", ".sh"), limit=14),
    "tp2": walk_filtered(lr / "TP2", (".md", ".py", ".sh"), limit=14),
    "tp3": walk_filtered(lr / "TP3", (".md", ".py", ".sh"), limit=14),
})

# 7. Ciencia-da-Computacao (PB)
cc = REPOS / "Ciencia-da-Computacao"
save_index("pb-ciencia-computacao", {
    "overview": collect_files(cc, ["TP1/algoritmos/algoritmos.py", "TP1/dados/dados.py", "TP1/README.md"]),
    "tp2": walk_filtered(cc / "tp2", (".py", ".c", ".md"), limit=14),
    "tp3": walk_filtered(cc / "TP3", (".py", ".c", ".md"), limit=14),
    "tp4": walk_filtered(cc / "TP4", (".py", ".c", ".md"), limit=14),
    "tp5": walk_filtered(cc / "TP5", (".py", ".c", ".md"), limit=14),
})

# 8. Desenvolvimento_Seguro-TP (eventos-api)
ds = REPOS / "Desenvolvimento_Seguro-TP"
save_index("desenvolvimento-seguro-tp", {
    "overview": collect_files(ds, ["README.md", "main.py", "requirements.txt", "app/core/limiter.py", "app/auth/security.py", "app/auth/dependencies.py"]),
    "routes": walk_filtered(ds / "app/routes", (".py",), limit=10),
    "models": walk_filtered(ds / "app/models", (".py",), limit=10),
    "docs": walk_filtered(ds / "docs", (".md",), limit=8),
})

# 9. MedSync API (AT)
save_index("medsync-api", {
    "overview": collect_files(LOCAL_MEDSYNC, ["README.md", "Dockerfile", "requirements.txt", "app/main.py", "app/core/middleware.py", "app/core/security.py", "app/core/dependencies.py"]),
    "routes": walk_filtered(LOCAL_MEDSYNC / "app/routes", (".py",), limit=10),
    "models": walk_filtered(LOCAL_MEDSYNC / "app/models", (".py",), limit=10),
    "tests": walk_filtered(LOCAL_MEDSYNC / "tests", (".py",), limit=8),
    "security": collect_files(LOCAL_MEDSYNC, [
        "docs/relatorio_final_capstone_ex12_ex13.md",
        ".github/workflows/security-pipeline.yml",
        "scripts/zap_gate.py",
    ]),
})

# 10. Modelagem Preditiva e Agentes de IA
save_index("modelagem-preditiva", {
    "overview": collect_files(LOCAL_MP, ["at/README.md", "at/requirements.txt", "at/sistema_agente_churn.py", "at/api_http.py"]),
    "tp1": walk_filtered(LOCAL_MP / "tp1", (".py", ".md"), limit=8),
    "tp3": walk_filtered(LOCAL_MP / "tp3", (".py", ".md"), limit=10),
    "at": collect_files(LOCAL_MP / "at", [
        "config_agente.py",
        "saida_estruturada_assincrona.py",
        "tool_campos_entrada.py",
        "agente_api.py",
        "memoria.py",
        "pipeline_class_churn.py",
    ]),
})

# 11. Pentest Web (sanitized defensive summaries & PoC scripts only)
save_index("pentest-web", {
    "overview": collect_files(LOCAL_PENTEST, [
        "at/07_relatorio_final/relatorio_tecnico_capstone_vampi.md",
        "at/07_relatorio_final/checklist_cobertura_metodologica.md",
    ]),
    "governanca": walk_filtered(LOCAL_PENTEST / "at/00_governanca", (".md",), limit=6),
    "tp2": collect_files(LOCAL_PENTEST, ["tp2/relatorio_tecnico_tp2.md"]),
    "tp3": collect_files(LOCAL_PENTEST, ["tp3/relatorio_tecnico_tp3.md"]),
})

# 12. PB Análise e Segurança de Agentes de IA
save_index("pb-agentes-ia", {
    "overview": collect_files(LOCAL_PB, ["README.md", "fastapi/main.py", "fastapi/Dockerfile", "fastapi/requirements.txt"]),
    "fastapi": walk_filtered(LOCAL_PB / "fastapi", (".py",), limit=14, skip_dirs={"tests"}),
    "agent": walk_filtered(LOCAL_PB / "agent", (".py", ".md"), limit=10),
    "security": collect_files(LOCAL_PB, ["pentest/relatorio-final-tp5.md", "zap/scan_passivo_zap.md"]),
})
PY

echo "=== [2/2] Converting Jupyter notebooks to static JSON + PNG plots ==="
python3 - << 'PY'
import base64
import json
import os
import re
from pathlib import Path

NB_DIR = Path(os.environ["NOTEBOOKS_DIR"])
IMG_DIR = Path(os.environ["NB_IMG_DIR"])
DOCS_EDA = Path(os.environ["DOCS_EDA_DIR"])
LOCAL_MP = Path(os.environ["LOCAL_MP"])
LOCAL_PB = Path(os.environ["LOCAL_PB_AGENTES"])

SECRET_PATTERNS = [
    (re.compile(r'AIza[0-9A-Za-z\-_]{30,}'), '<REDACTED_GOOGLE_KEY>'),
    (re.compile(r'sk-[0-9A-Za-z\-_]{20,}'), '<REDACTED_API_KEY>'),
    (re.compile(r'gsk_[0-9A-Za-z]{20,}'), '<REDACTED_GROQ_KEY>'),
    (re.compile(r'ghp_[0-9A-Za-z]{30,}'), '<REDACTED_GH_TOKEN>'),
]

def clean_text(s: str, max_chars: int = 4000) -> str:
    for pat, repl in SECRET_PATTERNS:
        s = pat.sub(repl, s)
    if len(s) > max_chars:
        s = s[:max_chars] + "\n... [output truncated] ..."
    return s

def join_source(src) -> str:
    if isinstance(src, list):
        return "".join(src)
    return str(src or "")

def convert_notebook(src_path: Path, slug: str, title: str, max_cells: int = 80, max_images: int = 12):
    if not src_path.is_file():
        print(f"  SKIP missing {src_path}")
        return
    nb = json.loads(src_path.read_text(errors="replace"))
    out_img_dir = IMG_DIR / slug
    out_img_dir.mkdir(parents=True, exist_ok=True)
    for old in out_img_dir.glob("*.png"):
        old.unlink()

    kernel = nb.get("metadata", {}).get("kernelspec", {}).get("display_name", "Python 3")
    cells_out = []
    img_count = 0

    for idx, cell in enumerate(nb.get("cells", [])[:max_cells], start=1):
        ctype = cell.get("cell_type")
        if ctype not in ("markdown", "code"):
            continue
        source = clean_text(join_source(cell.get("source", "")), max_chars=5000).strip()
        if not source and not cell.get("outputs"):
            continue

        outputs_out = []
        if ctype == "code":
            for out in cell.get("outputs", []):
                otype = out.get("output_type")
                if otype == "stream":
                    txt = clean_text(join_source(out.get("text", "")), max_chars=3000)
                    if txt.strip():
                        outputs_out.append({"kind": "text", "text": txt})
                elif otype in ("execute_result", "display_data"):
                    data = out.get("data", {})
                    if "image/png" in data and img_count < max_images:
                        raw_b64 = data["image/png"]
                        if isinstance(raw_b64, list):
                            raw_b64 = "".join(raw_b64)
                        raw_bytes = base64.b64decode(raw_b64)
                        if len(raw_bytes) <= 800_000:
                            img_count += 1
                            img_name = f"cell_{idx}_{img_count}.png"
                            (out_img_dir / img_name).write_bytes(raw_bytes)
                            outputs_out.append({
                                "kind": "image",
                                "imageUrl": f"/demos/2026/notebooks/{slug}/{img_name}",
                                "alt": f"{title} — cell {idx} plot {img_count}",
                            })
                    elif "text/plain" in data:
                        txt = clean_text(join_source(data["text/plain"]), max_chars=2500)
                        if txt.strip() and not txt.strip().startswith("<Figure "):
                            outputs_out.append({"kind": "text", "text": txt})
                elif otype == "error":
                    ename = out.get("ename", "Error")
                    evalue = out.get("evalue", "")
                    outputs_out.append({"kind": "text", "text": clean_text(f"{ename}: {evalue}")})

        cells_out.append({
            "index": idx,
            "type": ctype,
            "source": source,
            **({"outputs": outputs_out} if outputs_out else {}),
        })

    out_path = NB_DIR / f"{slug}.json"
    out_path.write_text(json.dumps({
        "title": title,
        "kernel": kernel,
        "cells": cells_out,
    }, ensure_ascii=False))
    print(f"  converted {out_path.name}: {len(cells_out)} cells, {img_count} images, {out_path.stat().st_size} bytes")

convert_notebook(DOCS_EDA / "marcos_ryan_DR1_AT.ipynb", "eda-estatistica-at", "Estatística Aplicada & EDA (DR1 AT)", max_cells=70, max_images=8)
convert_notebook(LOCAL_MP / "at/modelagem_churn.ipynb", "modelagem-preditiva-churn", "Modelagem Preditiva de Churn (DR3 AT)", max_cells=40, max_images=8)
convert_notebook(LOCAL_PB / "eda/eda_tp3.ipynb", "pb-agentes-eda", "EDA — Agentes de IA & Suporte (PB TP3)", max_cells=80, max_images=10)
PY

echo "=== Done sync-2026-demos ==="
