#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
REPOS_DIR="${REPOS_DIR:-$ROOT_DIR/../repos}"
DEMOS_DIR="$ROOT_DIR/public/demos/2025"
CODE_DIR="$ROOT_DIR/public/code-index/2025"
DB_DIAGRAM_PATH="${DB_DIAGRAM_PATH:-}"
BUILD_ROOT="$(mktemp -d "${TMPDIR:-/tmp}/infnet-sync-2025.XXXXXX")"
trap 'rm -rf "$BUILD_ROOT"' EXIT

mkdir -p "$DEMOS_DIR" "$CODE_DIR"

echo "=== [1/2] Building Teste-FJ (Extension React + Tailwind) with createHashRouter ==="
BUILD_FJ="$BUILD_ROOT/teste-fj"
export REPOS_DIR CODE_DIR BUILD_FJ DB_DIAGRAM_PATH
rm -rf "$BUILD_FJ"
cp -a "$REPOS_DIR/Teste-FJ" "$BUILD_FJ"
rm -rf "$BUILD_FJ/.git"

python3 - << 'PY'
import os
from pathlib import Path

build_fj = Path(os.environ["BUILD_FJ"])
routes = build_fj / "src/routes/index.tsx"
txt = routes.read_text()
txt = txt.replace("createBrowserRouter", "createHashRouter")
routes.write_text(txt)

vite_cfg = build_fj / "vite.config.ts"
vtxt = vite_cfg.read_text()
if "base:" not in vtxt:
    vtxt = vtxt.replace("plugins: [react()],", "base: './',\n  plugins: [react()],")
vite_cfg.write_text(vtxt)
PY

pushd "$BUILD_FJ" >/dev/null
npm ci --ignore-scripts --no-audit --no-fund --silent
npx vite build --base="./"
popd >/dev/null

rm -rf "$DEMOS_DIR/teste-fj"
cp -a "$BUILD_FJ/dist" "$DEMOS_DIR/teste-fj"
rm -rf "$BUILD_FJ"

echo "=== [2/2] Extracting sanitized 2025.1 code indexes into public/code-index/2025 ==="
python3 - << 'PY'
import json
import os
from pathlib import Path

REPOS = Path(os.environ["REPOS_DIR"])
CODE_DIR = Path(os.environ["CODE_DIR"])
CODE_DIR.mkdir(parents=True, exist_ok=True)

BLOCKED_NAMES = {
    "settings.py",
    "appsettings.json",
    "appsettings.development.json",
    ".env",
    "instructions.md",
}

def read_clean(path: Path, max_chars: int = 12000) -> str:
    txt = path.read_text(errors="replace").strip()
    txt = txt.replace('"supersecretkey"', '"<DEV_SECRET_KEY>"')
    if len(txt) > max_chars:
        txt = txt[:max_chars] + "\n\n// ... truncated for browser viewer ..."
    return txt

def collect_files(base: Path, rel_paths: list[str]) -> dict[str, str]:
    out = {}
    for rel in rel_paths:
        p = base / rel
        if p.is_file() and p.name.lower() not in BLOCKED_NAMES:
            out[rel] = read_clean(p)
    return out

def walk_filtered(base: Path, exts: tuple[str, ...], limit: int = 18, skip_dirs: set[str] | None = None) -> dict[str, str]:
    skip = {"bin", "obj", "target", ".git", "node_modules", "Migrations", "__pycache__"}
    if skip_dirs:
        skip |= skip_dirs
    items = {}
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in skip)
        for fn in sorted(files):
            if fn.lower() in BLOCKED_NAMES or fn.endswith(".Designer.cs"):
                continue
            if fn.endswith(exts) or fn in ("pom.xml", "build.gradle.kts", "Dockerfile", "requirements.txt", "package.json"):
                p = Path(root) / fn
                rel = str(p.relative_to(base))
                items[rel] = read_clean(p)
                if len(items) >= limit:
                    return items
    return items

# 1. TP-C-Sharp
tp_cs_base = REPOS / "TP-C-Sharp/TP-C#"
tp_cs = {
    "overview": collect_files(tp_cs_base, ["TP-C#.csproj", "Program.cs"]),
    "tp1": collect_files(tp_cs_base, ["TP1/Exercises.cs", "Program.cs"]),
    "tp2": {f"TP2/Exercise{i:02d}.cs": read_clean(tp_cs_base / f"TP2/Exercise{i:02d}.cs") for i in range(1, 13) if (tp_cs_base / f"TP2/Exercise{i:02d}.cs").is_file()},
    "tp3": {
        **{f"TP3/Exercise{i:02d}.cs": read_clean(tp_cs_base / f"TP3/Exercise{i:02d}.cs") for i in range(1, 13) if (tp_cs_base / f"TP3/Exercise{i:02d}.cs").is_file()},
        **{f"TP3/Classes/{p.name}": read_clean(p) for p in sorted((tp_cs_base / "TP3/Classes").glob("*.cs"))},
    },
}
(CODE_DIR / "tp-c-sharp.json").write_text(json.dumps(tp_cs, ensure_ascii=False))

# 2. AT-C-Sharp
at_cs_base = REPOS / "AT-C-Sharp/AT-C-Sharp"
at_cs = {"overview": collect_files(at_cs_base, ["AT-C-Sharp.csproj", "Program.cs"])}
for i in range(1, 13):
    ex_dir = at_cs_base / f"AT/Exercise{i:02d}"
    if ex_dir.is_dir():
        at_cs[f"ex{i:02d}"] = walk_filtered(ex_dir, (".cs",), limit=10)
(CODE_DIR / "at-c-sharp.json").write_text(json.dumps(at_cs, ensure_ascii=False))

# 3. TP-C-Sharp_Razor
razor_base = REPOS / "TP-C-Sharp_Razor"
razor_idx = {
    "overview": collect_files(razor_base, ["TP1-Console/Program.cs", "TP1-Razor/Program.cs", "TP2-Razor/Program.cs", "TP3-Razor/Program.cs", "TP3-Razor/Data/CityBreaksContext.cs"]),
    "tp1": {
        **walk_filtered(razor_base / "TP1-Console", (".cs",), limit=10),
        **walk_filtered(razor_base / "TP1-Razor", (".cs", ".cshtml"), limit=12),
    },
    "tp2": walk_filtered(razor_base / "TP2-Razor", (".cs", ".cshtml"), limit=18),
    "tp3": walk_filtered(razor_base / "TP3-Razor", (".cs", ".cshtml"), limit=20),
}
(CODE_DIR / "tp-c-sharp-razor.json").write_text(json.dumps(razor_idx, ensure_ascii=False))

# 4. TurisManager
turis_base = REPOS / "TurisManager/TurisManager"
turis_idx = {
    "overview": {
        **collect_files(turis_base, [
            "TurisManager.csproj",
            "Dockerfile",
            "Program.cs",
            "Data/TurisManagerContext.cs",
            "Models/Cliente.cs",
            "Models/PaisDestino.cs",
            "Models/CidadeDestino.cs",
            "Models/PacoteTuristico.cs",
            "Models/Reserva.cs",
            "Pages/Auth/Login.cshtml.cs",
            "Pages/PacotesTuristicos/CriarPacotes.cshtml.cs",
            "Pages/PacotesTuristicos/Index.cshtml.cs",
            "Pages/Reservas/CriarReserva.cshtml.cs",
            "Pages/Notas/VerNotas.cshtml.cs",
        ]),
    }
}
(CODE_DIR / "turismanager.json").write_text(json.dumps(turis_idx, ensure_ascii=False))

# 5. TP-Java
tp_java_base = REPOS / "TP-Java"
tp_java_src = tp_java_base / "src/main/java/org/example"
tp_java = {
    "overview": collect_files(tp_java_base, ["pom.xml", "src/main/java/org/example/Main.java"]),
    "tp1": walk_filtered(tp_java_src / "tp1", (".java",), limit=8),
    "tp2": walk_filtered(tp_java_src / "tp2", (".java",), limit=14),
    "tp3": walk_filtered(tp_java_src / "tp3", (".java",), limit=20),
}
(CODE_DIR / "tp-java.json").write_text(json.dumps(tp_java, ensure_ascii=False))

# 6. AT-Java
at_java_base = REPOS / "AT-Java"
at_java = {"overview": collect_files(at_java_base, ["pom.xml", "src/main/java/org/example/Main.java"])}
for i in range(1, 13):
    ex_dir = at_java_base / f"src/main/java/org/example/AT/Exercise{i:02d}"
    if ex_dir.is_dir():
        at_java[f"ex{i:02d}"] = walk_filtered(ex_dir, (".java",), limit=10)
(CODE_DIR / "at-java.json").write_text(json.dumps(at_java, ensure_ascii=False))

# 7. TP-WebJava
wj_base = REPOS / "TP-WebJava"
wj_idx = {
    "overview": collect_files(wj_base, ["pom.xml", "src/main/java/org/example/Main.java"]),
    "tp1": {
        "src/main/java/org/example/tp1/ScientificCalculator.java": read_clean(wj_base / "src/main/java/org/example/tp1/ScientificCalculator.java"),
        "src/test/java/org/example/tp1/ScientificCalculatorTest.java": read_clean(wj_base / "src/test/java/org/example/tp1/ScientificCalculatorTest.java"),
    },
    "tp2": {
        **walk_filtered(wj_base / "src/main/java/org/example/tp2", (".java",), limit=10),
        **walk_filtered(wj_base / "src/test/java/org/example/tp2", (".java",), limit=10),
    },
    "tp3": {
        **walk_filtered(wj_base / "src/main/java/org/example/tp3", (".java",), limit=10),
        **walk_filtered(wj_base / "src/test/java/org/example/tp3", (".java",), limit=6),
    },
}
(CODE_DIR / "tp-webjava.json").write_text(json.dumps(wj_idx, ensure_ascii=False))

# 8. ToDo-API
todo_base = REPOS / "ToDo-API"
todo_idx = {
    "overview": collect_files(todo_base, [
        "build.gradle.kts",
        "Dockerfile",
        "src/main/java/org/example/Main.java",
        "src/main/java/org/example/controller/TaskController.java",
        "src/main/java/org/example/model/Task.java",
        "src/test/java/org/example/controller/TaskControllerTest.java",
    ])
}
(CODE_DIR / "todo-api.json").write_text(json.dumps(todo_idx, ensure_ascii=False))

# 9. Projeto-Backend (Camisa+ PDV)
pb_base = REPOS / "Projeto-Backend"
pb_idx = {
    "overview": {
        **collect_files(pb_base, [
            "pom.xml",
            "src/main/java/org/pdv/Main.java",
            "src/main/java/org/pdv/domain/product/Product.java",
            "src/main/java/org/pdv/domain/brand/Brand.java",
            "src/main/java/org/pdv/domain/category/Category.java",
            "src/main/java/org/pdv/domain/transaction/Transaction.java",
            "src/main/java/org/pdv/domain/transaction/OrderItem.java",
            "src/main/java/org/pdv/service/product/ProductService.java",
            "src/main/java/org/pdv/service/transaction/TransactionService.java",
            "src/main/java/org/pdv/repository/transaction/InFileTransactionRepository.java",
        ]),
        **walk_filtered(pb_base / "src/test/java", (".java",), limit=6),
    }
}
(CODE_DIR / "projeto-backend.json").write_text(json.dumps(pb_idx, ensure_ascii=False))

# 10. Teste-FJ
fj_base = REPOS / "Teste-FJ"
fj_idx = {
    "overview": collect_files(fj_base, [
        "package.json",
        "src/routes/index.tsx",
        "src/views/Home/index.tsx",
        "src/views/Personal/index.tsx",
        "src/views/Details/index.tsx",
        "src/components/PersonalCard/index.tsx",
        "src/layout/Header/index.tsx",
    ])
}
(CODE_DIR / "teste-fj.json").write_text(json.dumps(fj_idx, ensure_ascii=False))

# 11. TaskFlow (omitting taskflow/settings.py for safety)
tf_base = REPOS / "TaskFlow"
tf_idx = {
    "overview": collect_files(tf_base, [
        "manage.py",
        "requirements.txt",
        "taskflow/urls.py",
        "task/models.py",
        "task/views.py",
        "task/urls.py",
        "task/account/views.py",
        "task/admin.py",
        "task/tests.py",
    ])
}
(CODE_DIR / "taskflow.json").write_text(json.dumps(tf_idx, ensure_ascii=False))

# 12. TP-Python (25E3)
tppy_base = REPOS / "TP-Python"
tppy_idx = {
    "overview": collect_files(tppy_base, ["README.md", "requirements.txt", "create_structure.py", "tp1/run_all.py"]),
    "tp1": {f"tp1/ex{i:02d}/main.py": read_clean(tppy_base / f"tp1/ex{i:02d}/main.py") for i in range(1, 13) if (tppy_base / f"tp1/ex{i:02d}/main.py").is_file()},
    "tp2": collect_files(tppy_base, ["tp2/tp2.py"]),
    "tp3": {f"tp3/ex{i:02d}/main.py": read_clean(tppy_base / f"tp3/ex{i:02d}/main.py") for i in range(1, 13) if (tppy_base / f"tp3/ex{i:02d}/main.py").is_file()},
}
(CODE_DIR / "tp-python.json").write_text(json.dumps(tppy_idx, ensure_ascii=False))

# 13. CashWave (25E4 / PB stage)
cw_base = REPOS / "CashWave"
cw_idx = {
    "overview": {
        **collect_files(cw_base, ["main.py", "core/product.py", "core/cashier.py", "data/db.py", "data/db.sql"]),
    }
}
(CODE_DIR / "cashwave.json").write_text(json.dumps(cw_idx, ensure_ascii=False))

# 14. PiPulse (25E4 / PB stage)
pp_base = REPOS / "PiPulse"
pp_idx = {
    "overview": collect_files(pp_base, [
        "README.md",
        "requirements.txt",
        "app.py",
        "main.py",
        "core/tasks.py",
        "templates/index.html",
        "templates/add_task.html",
    ])
}
(CODE_DIR / "pipulse.json").write_text(json.dumps(pp_idx, ensure_ascii=False))

# 15. PyBooks (25E4 / PB Data & SQL)
pb_py_base = REPOS / "PyBooks"
pb_py_idx = {
    "overview": collect_files(pb_py_base, ["README.md", "requirements.txt", ".env.example"]),
    "tp1": walk_filtered(pb_py_base / "TP1", (".py", ".html"), limit=10),
    "tp2": walk_filtered(pb_py_base / "TP2", (".sql",), limit=6),
    "tp3": walk_filtered(pb_py_base / "TP3", (".sql", ".py"), limit=8),
    "tp4": walk_filtered(pb_py_base / "TP4", (".py",), limit=8),
    "tp5": walk_filtered(pb_py_base / "tp5", (".py", ".sql"), limit=8),
}
(CODE_DIR / "pybooks.json").write_text(json.dumps(pb_py_idx, ensure_ascii=False))

# 16. AT-PythonData (25E4 / Python Para Dados)
apd_base = REPOS / "AT-PythonData"
apd_idx = {
    "overview": collect_files(apd_base, ["main.py", "pipeline/data_store.py", "dados_scraping.csv", "dados_scraping.json"]),
}
for i in range(1, 13):
    matches = list((apd_base / "pipeline").glob(f"ex{i:02d}_*.py"))
    if matches:
        apd_idx[f"ex{i:02d}"] = {f"pipeline/{matches[0].name}": read_clean(matches[0])}
(CODE_DIR / "at-pythondata.json").write_text(json.dumps(apd_idx, ensure_ascii=False))

# 17. NewsAnalyser (25E4 / Local AI Agents)
na_base = REPOS / "NewsAnalyser"
na_idx = {
    "overview": collect_files(na_base, ["readme.md", "requirements.txt", ".env.example", "agent.py", "app.py"]),
}
(CODE_DIR / "newsanalyser.json").write_text(json.dumps(na_idx, ensure_ascii=False))

# 18. SQL & Relational Modeling DBML index (25E3)
db_diag_env = os.environ.get("DB_DIAGRAM_PATH", "")
if db_diag_env and Path(db_diag_env).is_file():
    raw_dbml = read_clean(Path(db_diag_env))
    (CODE_DIR / "sql-modeling.json").write_text(
        json.dumps({"overview": {"DB_diagram.dbml": raw_dbml}}, ensure_ascii=False)
    )

for p in sorted(CODE_DIR.glob("*.json")):
    print(f"wrote {p.name}: {p.stat().st_size} bytes")
PY

echo "Sync 2025.1 completed!"
