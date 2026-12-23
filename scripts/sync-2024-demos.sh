#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
REPOS_DIR="${REPOS_DIR:-$ROOT_DIR/../repos}"
DEMOS_DIR="$ROOT_DIR/public/demos/2024"
CODE_DIR="$ROOT_DIR/public/code-index/2024"
BUILD_ROOT="$(mktemp -d "${TMPDIR:-/tmp}/infnet-sync-2024.XXXXXX")"
trap 'rm -rf "$BUILD_ROOT"' EXIT
export REPOS_DIR DEMOS_DIR CODE_DIR

mkdir -p "$DEMOS_DIR" "$CODE_DIR"

echo "=== [1/4] Syncing E1-E2 static HTML/CSS/JS exercises (case-insensitive exclusion of instructions.md) ==="
python3 - << 'PY'
import json, os, re, shutil

repos_dir = os.environ["REPOS_DIR"]
demos_dir = os.environ["DEMOS_DIR"]
code_dir = os.environ["CODE_DIR"]

e12_map = [
    ("TP-HTML_CSS", "html-css"),
    ("Infnet-JavaScript_1", "js1"),
    ("Infnet-JavaScript_2", "js2"),
    ("Infnet-Interatividade_Web", "interatividade-web"),
]

replit_re = re.compile(r'<script[^>]*replit-badge[^"\']*\.js[^>]*>.*?</script>\s*', re.I | re.S)

for repo_name, slug in e12_map:
    src_root = os.path.join(repos_dir, repo_name, "src")
    dst_root = os.path.join(demos_dir, slug)
    if os.path.exists(dst_root):
        shutil.rmtree(dst_root)
    os.makedirs(dst_root, exist_ok=True)

    for grp in sorted(os.listdir(src_root)):
        grp_path = os.path.join(src_root, grp)
        if not os.path.isdir(grp_path):
            continue
        code_bundle = {}
        for ex in sorted(os.listdir(grp_path)):
            ex_src = os.path.join(grp_path, ex)
            if not os.path.isdir(ex_src):
                continue
            ex_dst = os.path.join(dst_root, grp, ex)
            os.makedirs(ex_dst, exist_ok=True)

            # Collect referenced local assets from html/css/js so we don't copy prompt screenshots
            referenced = set()
            ex_files = {}
            for root, dirs, files in os.walk(ex_src):
                for fn in files:
                    if fn.lower() == "instructions.md":
                        continue
                    rel = os.path.relpath(os.path.join(root, fn), ex_src)
                    ext = os.path.splitext(fn)[1].lower()
                    if ext in (".html", ".css", ".js"):
                        txt = open(os.path.join(root, fn), errors="replace").read()
                        if ext == ".html":
                            txt = replit_re.sub("", txt)
                        out_p = os.path.join(ex_dst, rel)
                        os.makedirs(os.path.dirname(out_p), exist_ok=True)
                        open(out_p, "w").write(txt)
                        if rel in ("index.html", "style.css", "script.js") and txt.strip():
                            ex_files[rel] = txt.strip()
                        for m in re.findall(r'["\']([^"\']+\.(?:png|jpe?g|gif|webp|svg))["\']', txt, re.I):
                            referenced.add(os.path.normpath(m))

            # Copy local assets (and .lesson/assets if referenced)
            for root, dirs, files in os.walk(ex_src):
                for fn in files:
                    if fn.lower() == "instructions.md":
                        continue
                    ext = os.path.splitext(fn)[1].lower()
                    if ext in (".html", ".css", ".js", ".md"):
                        continue
                    rel = os.path.relpath(os.path.join(root, fn), ex_src)
                    # Copy if referenced or inside assets/img/image/.lesson
                    if rel in referenced or any(p in rel.lower() for p in ("asset", "img", "image", ".lesson")) or fn.lower() in ("logo.png", "infnet.jpg", "rick.jpg", "graos.jpg", "cafe.jpg", "close.png", "image.jpeg"):
                        out_p = os.path.join(ex_dst, rel)
                        os.makedirs(os.path.dirname(out_p), exist_ok=True)
                        shutil.copy2(os.path.join(root, fn), out_p)

            code_bundle[ex] = ex_files

        json.dump(code_bundle, open(os.path.join(code_dir, f"{slug}-{grp.lower()}.json"), "w"), ensure_ascii=False)
    print(f"  Synced {repo_name} -> {slug}")
PY

build_vite_multi() {
  local repo="$1"
  local slug="$2"
  local tmp="$BUILD_ROOT/$slug"
  echo "  Building Vite multi-entry: $repo -> $slug"
  rm -rf "$tmp" "$DEMOS_DIR/$slug"
  cp -r "$REPOS_DIR/$repo" "$tmp"
  (cd "$tmp" && npm ci --ignore-scripts --silent >/dev/null 2>&1 && npx vite build --base="/demos/2024/$slug/" >/dev/null)
  mv "$tmp/dist" "$DEMOS_DIR/$slug"
  rm -rf "$tmp"
}

echo "=== [2/4] Building E3 Vite Multi-Entry repos ==="
build_vite_multi "TP-Fundamentos_React" "react-fundamentos"
build_vite_multi "TP-Mobile_First" "mobile-first"
build_vite_multi "AT-Mobile_First" "mobile-first-at"

echo "=== [3/4] Building E3-E4 Standalone Vite Apps (safe hash routing + offline mocks) ==="

# 3a. Elysium-Hotel
TMP="$BUILD_ROOT/elysium-hotel"
export TMP
rm -rf "$TMP" "$DEMOS_DIR/elysium-hotel"
cp -r "$REPOS_DIR/Elysium-Hotel" "$TMP"
python3 - << 'PY'
import os
base = os.path.join(os.environ["TMP"], "src")
for root, _, files in os.walk(base):
    for fn in files:
        if not fn.endswith((".js", ".jsx", ".ts", ".tsx")): continue
        p = os.path.join(root, fn)
        t = open(p).read()
        t = t.replace("createBrowserRouter", "createHashRouter")
        t = t.replace("/AT-Fundamentos_React/", "/").replace("/AT-Fundamentos_React", "/")
        open(p, "w").write(t)
PY
(cd "$TMP" && npm ci --ignore-scripts --silent >/dev/null 2>&1 && npx vite build --base="/demos/2024/elysium-hotel/" >/dev/null)
mv "$TMP/dist" "$DEMOS_DIR/elysium-hotel"
rm -rf "$TMP"
echo "  Built Elysium-Hotel"

# 3b. ReelCine (safe offline mock TMDB, zero API key)
TMP="$BUILD_ROOT/reelcine"
export TMP
rm -rf "$TMP" "$DEMOS_DIR/reelcine"
cp -r "$REPOS_DIR/ReelCine" "$TMP"
python3 - << 'PY'
import os
base = os.path.join(os.environ["TMP"], "src")
for root, _, files in os.walk(base):
    for fn in files:
        if not fn.endswith((".js", ".jsx", ".ts", ".tsx")): continue
        p = os.path.join(root, fn)
        t = open(p).read()
        t = t.replace("createBrowserRouter", "createHashRouter")
        t = t.replace("/ReelCine/", "/").replace("/ReelCine", "/")
        open(p, "w").write(t)

mock_tmdb = '''const MOCK_MOVIES = [
  { id: 101, title: "Interstellar", name: "Interstellar", overview: "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.", poster_path: "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg", release_date: "2014-11-05", vote_average: 8.4, genres: [{id: 12, name: "Adventure"}, {id: 878, name: "Sci-Fi"}], media_type: "movie" },
  { id: 102, title: "Dune: Part Two", name: "Dune: Part Two", overview: "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.", poster_path: "/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg", release_date: "2024-02-27", vote_average: 8.2, genres: [{id: 878, name: "Sci-Fi"}, {id: 12, name: "Adventure"}], media_type: "movie" },
  { id: 103, title: "Spider-Man: Across the Spider-Verse", name: "Spider-Man: Across the Spider-Verse", overview: "Miles Morales catapults across the Multiverse, encountering a team of Spider-People charged with protecting its existence.", poster_path: "/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg", release_date: "2023-05-31", vote_average: 8.4, genres: [{id: 16, name: "Animation"}, {id: 28, name: "Action"}], media_type: "movie" },
  { id: 104, title: "The Matrix", name: "The Matrix", overview: "Set in the 22nd century, The Matrix tells the story of a computer hacker who joins a group of underground insurgents.", poster_path: "/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg", release_date: "1999-03-31", vote_average: 8.2, genres: [{id: 28, name: "Action"}, {id: 878, name: "Sci-Fi"}], media_type: "movie" }
];
const MOCK_TV = [
  { id: 201, title: "Mr. Robot", name: "Mr. Robot", overview: "A cybersecurity engineer and vigilante hacker is recruited by an insurrectionary anarchist group.", poster_path: "/oKIBhzZzDX07SoE2bOLhq2EE8rf.jpg", first_air_date: "2015-05-27", release_date: "2015-05-27", vote_average: 8.3, genres: [{id: 80, name: "Crime"}, {id: 18, name: "Drama"}], media_type: "tv" },
  { id: 202, title: "Severance", name: "Severance", overview: "Mark leads a team of office workers whose memories have been surgically divided between their work and personal lives.", poster_path: "/lFf6LLrQjYldcZItzOkGmMMigP7.jpg", first_air_date: "2022-02-17", release_date: "2022-02-17", vote_average: 8.4, genres: [{id: 18, name: "Drama"}, {id: 9648, name: "Mystery"}], media_type: "tv" }
];
export const fetchMovies = async () => MOCK_MOVIES;
export const fetchTVs = async () => MOCK_TV;
export const searchMulti = async (q) => [...MOCK_MOVIES, ...MOCK_TV].filter(x => (x.title || x.name).toLowerCase().includes((q || "").toLowerCase()));
export const fetchMovieDetails = async (id) => [...MOCK_MOVIES, ...MOCK_TV].find(x => String(x.id) === String(id)) || MOCK_MOVIES[0];
'''
open(f"{base}/services/tmdbService.js", "w").write(mock_tmdb)
PY
(cd "$TMP" && npm ci --ignore-scripts --silent >/dev/null 2>&1 && npx vite build --base="/demos/2024/reelcine/" >/dev/null)
mv "$TMP/dist" "$DEMOS_DIR/reelcine"
rm -rf "$TMP"
echo "  Built ReelCine (offline mock)"

# 3c. Baby-Track (safe localStorage auth mock, zero Supabase secrets)
TMP="$BUILD_ROOT/baby-track"
export TMP
rm -rf "$TMP" "$DEMOS_DIR/baby-track"
cp -r "$REPOS_DIR/Baby-Track" "$TMP"
python3 - << 'PY'
import os
base = os.path.join(os.environ["TMP"], "src")
for root, _, files in os.walk(base):
    for fn in files:
        if not fn.endswith((".js", ".jsx", ".ts", ".tsx")): continue
        p = os.path.join(root, fn)
        t = open(p).read()
        t = t.replace("createBrowserRouter", "createHashRouter")
        t = t.replace("/Baby-Track/", "/").replace("/Baby-Track", "/")
        open(p, "w").write(t)

mock_supa = '''const DEMO_USER = { id: "demo-parent-01", email: "demo@infnet-library.local" };
const KEY = "baby_track_demo_session";
if (!localStorage.getItem(KEY)) localStorage.setItem(KEY, JSON.stringify(DEMO_USER));
const listeners = new Set<(event: string, session: any) => void>();
export const supabase: any = {
  auth: {
    async getSession() {
      const raw = localStorage.getItem(KEY);
      const user = raw ? JSON.parse(raw) : null;
      return { data: { session: user ? { user } : null }, error: null };
    },
    onAuthStateChange(cb: (event: string, session: any) => void) {
      listeners.add(cb);
      return { data: { subscription: { unsubscribe: () => listeners.delete(cb) } } };
    },
    async signInWithPassword({ email }: { email: string; password: string }) {
      const user = { id: "demo-parent-01", email: email || DEMO_USER.email };
      localStorage.setItem(KEY, JSON.stringify(user));
      listeners.forEach((cb) => cb("SIGNED_IN", { user }));
      return { data: { user, session: { user } }, error: null };
    },
    async signUp({ email }: { email: string; password: string }) {
      return this.signInWithPassword({ email, password: "demo" });
    },
    async signOut() {
      localStorage.removeItem(KEY);
      listeners.forEach((cb) => cb("SIGNED_OUT", null));
      return { error: null };
    },
  },
};
'''
open(f"{base}/services/supabaseClient.ts", "w").write(mock_supa)
PY
(cd "$TMP" && npm ci --ignore-scripts --silent >/dev/null 2>&1 && npx vite build --base="/demos/2024/baby-track/" >/dev/null)
mv "$TMP/dist" "$DEMOS_DIR/baby-track"
rm -rf "$TMP"
echo "  Built Baby-Track (local auth mock)"

echo "=== [4/4] Building E4 Expo Web Apps ==="
build_expo() {
  local repo="$1"
  local slug="$2"
  local tmp="$BUILD_ROOT/$slug"
  echo "  Building Expo Web: $repo -> $slug"
  rm -rf "$tmp" "$DEMOS_DIR/$slug"
  cp -r "$REPOS_DIR/$repo" "$tmp"
  if [ "$repo" = "App-ReelCine" ]; then
    python3 -c "
import json
p = '$tmp/package.json'
d = json.load(open(p))
d['main'] = 'App/index.js'
json.dump(d, open(p, 'w'), indent=2)
"
    cat > "$tmp/App/services/tmdbService.jsx" << 'JSX'
const MOCK_MOVIES = [
  { id: 101, title: "Interstellar", overview: "Exploradores atravessam um buraco de minhoca em busca de um novo lar.", poster_path: "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg", release_date: "2014-11-05", vote_average: 8.4 },
  { id: 102, title: "Duna: Parte Dois", overview: "Paul Atreides se une aos Fremen enquanto busca justiça por sua família.", poster_path: "/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg", release_date: "2024-02-27", vote_average: 8.2 },
  { id: 103, title: "Homem-Aranha: Através do Aranhaverso", overview: "Miles Morales atravessa o Multiverso e encontra a Sociedade Aranha.", poster_path: "/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg", release_date: "2023-05-31", vote_average: 8.4 }
];
export const fetchMovies = async () => MOCK_MOVIES;
JSX
  fi
  python3 -c "
import json
p = '$tmp/app.json'
d = json.load(open(p))
d.setdefault('expo', {})['experiments'] = {'baseUrl': '/demos/2024/$slug'}
json.dump(d, open(p, 'w'), indent=2)
"
  (cd "$tmp" && npm ci --ignore-scripts --silent >/dev/null 2>&1 && npx expo export --platform web >/dev/null)
  mv "$tmp/dist" "$DEMOS_DIR/$slug"
  rm -rf "$tmp"
}

build_expo "TP-React_Native" "react-native"
build_expo "GitDash" "gitdash"
build_expo "Finance-Manager" "finance-manager"
build_expo "NASA-Images" "nasa-images"
build_expo "App-ReelCine" "app-reelcine"

echo "=== Extracting E3-E4 code indexes ==="
python3 - << 'PY'
import json, os

repos = os.environ["REPOS_DIR"]
out_dir = os.environ["CODE_DIR"]
os.makedirs(out_dir, exist_ok=True)

def dump_vite_multi(repo_name, out_name):
    data = {}
    src = os.path.join(repos, repo_name, "src")
    for grp in sorted(os.listdir(src)):
        gp = os.path.join(src, grp)
        if not os.path.isdir(gp): continue
        grp_data = {}
        for ex in sorted(os.listdir(gp)):
            ep = os.path.join(gp, ex)
            if not os.path.isdir(ep): continue
            files = {}
            for fn in sorted(os.listdir(ep)):
                fp = os.path.join(ep, fn)
                if os.path.isfile(fp) and fn.endswith((".jsx", ".tsx", ".js", ".css", ".html")):
                    txt = open(fp, errors="replace").read().strip()
                    if txt and fn != "index.html":
                        files[fn] = txt
            if not files and os.path.isfile(os.path.join(ep, "index.html")):
                files["index.html"] = open(os.path.join(ep, "index.html"), errors="replace").read().strip()
            grp_data[ex] = files
        json.dump(grp_data, open(os.path.join(out_dir, f"{out_name}-{grp.lower()}.json"), "w"), ensure_ascii=False)

dump_vite_multi("TP-Fundamentos_React", "react-fundamentos")
dump_vite_multi("TP-Mobile_First", "mobile-first")
dump_vite_multi("AT-Mobile_First", "mobile-first-at")

# React Native TPs
rn = {}
for tp in ("TP1", "TP2", "TP3"):
    tp_dir = os.path.join(repos, "TP-React_Native", "screens", tp)
    for sub in sorted(os.listdir(tp_dir)):
        fp = os.path.join(tp_dir, sub, "index.tsx")
        if os.path.isfile(fp):
            rn[f"{tp}/{sub}"] = {"index.tsx": open(fp, errors="replace").read().strip()}
json.dump(rn, open(os.path.join(out_dir, "react-native-tps.json"), "w"), ensure_ascii=False)

# Standalone key files preview
standalone = {
    "elysium-hotel": ["src/routes/index.jsx", "src/pages/Home/index.jsx", "src/components/HotelCard/index.jsx"],
    "reelcine": ["src/routes/index.jsx", "src/pages/Home/index.jsx", "src/components/MultiCard/index.jsx"],
    "baby-track": ["src/routes/index.tsx", "src/context/Auth/context.tsx", "src/views/Home/index.tsx"],
    "gitdash": ["App.js", "services/api/github.js"],
    "finance-manager": ["App.js"],
    "nasa-images": ["App.js", "api/nasa.js"],
    "app-reelcine": ["App.js", "App/services/tmdbService.jsx"],
}
repo_dirs = {
    "elysium-hotel": "Elysium-Hotel",
    "reelcine": "ReelCine",
    "baby-track": "Baby-Track",
    "gitdash": "GitDash",
    "finance-manager": "Finance-Manager",
    "nasa-images": "NASA-Images",
    "app-reelcine": "App-ReelCine",
}
for slug, paths in standalone.items():
    bundle = {"overview": {}}
    base = os.path.join(repos, repo_dirs[slug])
    for rel in paths:
        fp = os.path.join(base, rel)
        if os.path.isfile(fp):
            txt = open(fp, errors="replace").read().strip()
            bundle["overview"][rel] = txt
    json.dump(bundle, open(os.path.join(out_dir, f"{slug}.json"), "w"), ensure_ascii=False)

print("All code indexes generated.")
PY

if [ -n "${SYNC_ACL_SPEC:-}" ] && command -v setfacl >/dev/null 2>&1; then
  echo "=== Applying ACL spec ==="
  setfacl -R -m "$SYNC_ACL_SPEC" "$DEMOS_DIR" "$CODE_DIR"
  find "$DEMOS_DIR" "$CODE_DIR" -type d -exec setfacl -m "d:$SYNC_ACL_SPEC" {} +
fi
echo "DONE!"
