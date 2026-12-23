#!/usr/bin/env python3
"""Generate the complete 2024 catalog JSON files from authorial code & verified dates."""

import json
import os
import re
import shutil

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKS_DIR = os.path.join(ROOT_DIR, "src", "content", "works", "2024")
CODE_DIR = os.path.join(ROOT_DIR, "public", "code-index", "2024")
DEMOS_DIR = os.path.join(ROOT_DIR, "public", "demos", "2024")

if os.path.exists(WORKS_DIR):
    shutil.rmtree(WORKS_DIR)
os.makedirs(WORKS_DIR, exist_ok=True)


def infer_label_from_code(ex_id: str, files: dict[str, str], fallback_pt: str, fallback_en: str):
    html = files.get("index.html", "")
    jsx = files.get("App.jsx", "") or files.get("index.tsx", "")

    if html:
        m = re.search(r"<title>\s*([^<]{2,40}?)\s*</title>", html, re.I)
        if m:
            t = re.sub(r"\s+", " ", m.group(1)).strip()
            if t.lower() not in ("replit", "document", "react app", "vite + react"):
                return f"{ex_id} · {t[:28]}", f"{ex_id} · {t[:28]}"

    if jsx:
        m = re.search(r"import\s+([A-Z][A-Za-z0-9_]+)\s+from", jsx)
        if m and m.group(1) not in ("React", "StatusBar", "SafeAreaView"):
            name = m.group(1)
            return f"{ex_id} · {name}", f"{ex_id} · {name}"
        m2 = re.search(r"function\s+([a-zA-Z_][A-Za-z0-9_]+)\s*\(", jsx)
        if m2 and m2.group(1) != "App":
            name = m2.group(1)
            return f"{ex_id} · {name}", f"{ex_id} · {name}"

    return f"{ex_id} · {fallback_pt}", f"{ex_id} · {fallback_en}"


def build_exercises(code_index_file: str, demo_prefix: str, pt_prefix: str, en_prefix: str, obj_pt: str, obj_en: str, tags: list[str], use_subpath_html: bool = True):
    path = os.path.join(CODE_DIR, code_index_file)
    if not os.path.exists(path):
        return []
    bundle = json.load(open(path))
    items = []
    for ex_id in sorted(bundle.keys()):
        files = bundle[ex_id]
        l_pt, l_en = infer_label_from_code(ex_id, files, f"{pt_prefix} {ex_id}", f"{en_prefix} {ex_id}")
        demo_url = f"{demo_prefix}/{ex_id}/index.html" if use_subpath_html else demo_prefix
        items.append({
            "id": ex_id,
            "label": {"pt": l_pt, "en": l_en},
            "objective": {"pt": obj_pt, "en": obj_en},
            "demoUrl": demo_url,
            "tags": tags,
        })
    return items


def write_work(data: dict):
    out_path = os.path.join(WORKS_DIR, f"{data['id']}.json")
    json.dump(data, open(out_path, "w"), ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# 24E1 — Term 1 (Feb–Apr 2024)
# ---------------------------------------------------------------------------
html_groups = [
    ("tp1", "TP", "2024-02-18", "HTML5 & CSS3 — TP1", "HTML5 & CSS3 — TP1",
     "Marcação HTML5 básica, hierarquia de títulos, tags semânticas e primeiros seletores CSS externos.",
     "Basic HTML5 markup, heading hierarchy, semantic tags, and initial external CSS selectors.",
     "TP1"),
    ("tp2", "TP", "2024-03-04", "HTML5 & CSS3 — TP2", "HTML5 & CSS3 — TP2",
     "Listas, links, tabelas, imagens, áudio/vídeo e atributos de acessibilidade e navegação em HTML5.",
     "Lists, anchors, tables, media tags, and navigation/accessibility attributes in HTML5.",
     "TP2"),
    ("tp3", "TP", "2024-03-18", "HTML5 & CSS3 — TP3", "HTML5 & CSS3 — TP3",
     "Formulários HTML5, tipos de input, Box Model, posicionamento e estilização avançada em CSS3.",
     "HTML5 forms, input validation types, CSS Box Model, positioning, and layout styling.",
     "TP3"),
    ("prata", "TP", "2024-03-25", "HTML5 & CSS3 — Trilha Prata", "HTML5 & CSS3 — Silver Track",
     "Exercícios complementares de consolidação de layout, semântica e folhas de estilo.",
     "Complementary consolidation exercises covering layout, semantics, and stylesheets.",
     "Prata"),
    ("ouro", "TP", "2024-04-02", "HTML5 & CSS3 — Trilha Ouro", "HTML5 & CSS3 — Gold Track",
     "Desafios avançados de HTML5/CSS3 consolidando múltiplos layouts e páginas completas.",
     "Advanced HTML5/CSS3 challenges combining full multi-section page layouts.",
     "Ouro"),
]

for grp_slug, atype, dt, t_pt, t_en, o_pt, o_en, folder in html_groups:
    exs = build_exercises(
        f"html-css-{grp_slug}.json",
        f"/demos/2024/html-css/{folder}",
        "Atividade", "Task",
        "Implementação prática de estrutura HTML5 e estilização CSS3 executada no navegador.",
        "Practical HTML5 structure and CSS3 styling implementation running in the browser.",
        ["HTML5", "CSS3"],
    )
    write_work({
        "id": f"2024-e1-html-css-{grp_slug}",
        "year": 2024,
        "term": "24E1",
        "block": {"pt": "Fundamentos da Computação e Web", "en": "Computing & Web Foundations"},
        "discipline": {"pt": "Programação Web com HTML5 e CSS3", "en": "Web Programming with HTML5 & CSS3"},
        "kind": "playground",
        "assessmentType": atype,
        "date": dt,
        "dateSource": "pdf",
        "repoName": "TP-HTML_CSS",
        "repoUrl": "https://github.com/Phoenix7290/TP-HTML_CSS",
        "title": {"pt": f"{t_pt} ({len(exs)} itens)", "en": f"{t_en} ({len(exs)} items)"},
        "objective": {"pt": o_pt, "en": o_en},
        "learned": {
            "pt": "Base sólida de HTML semântico e CSS puro. Hoje eu padronizaria tokens com CSS Custom Properties e validaria acessibilidade com axe/Lighthouse.",
            "en": "Solid foundation in semantic HTML and vanilla CSS. Today I would standardize design tokens via CSS Custom Properties and enforce axe/Lighthouse checks.",
        },
        "stack": ["HTML5", "CSS3"],
        "demoStatus": "live-browser",
        "demoEntryUrl": exs[0]["demoUrl"] if exs else "",
        "codeIndexUrl": f"/code-index/2024/html-css-{grp_slug}.json",
        "supportsMobileToggle": True,
        "exercises": exs,
    })

js1_groups = [
    ("tp1", "TP", "2024-02-20", "JavaScript 1 — TP1", "JavaScript 1 — TP1",
     "Variáveis, tipos primitivos, operadores aritméticos e primeiros scripts no navegador.",
     "Variables, primitive types, arithmetic operators, and initial browser scripts.",
     "TP1"),
    ("tp2", "TP", "2024-03-05", "JavaScript 1 — TP2", "JavaScript 1 — TP2",
     "Condicionais if/else, switch, lógica booleana e validação de entradas com prompt/DOM.",
     "Conditionals (if/else, switch), boolean logic, and user input validation.",
     "TP2"),
    ("tp3", "TP", "2024-03-19", "JavaScript 1 — TP3", "JavaScript 1 — TP3",
     "Estruturas de repetição, funções declaradas e manipulação inicial de strings e números.",
     "Loops, function declarations, and string/number transformations.",
     "TP3"),
    ("prata", "TP", "2024-03-26", "JavaScript 1 — Trilha Prata", "JavaScript 1 — Silver Track",
     "Prática extra de algoritmos básicos, controle de fluxo e funções reutilizáveis.",
     "Extra practice on foundational algorithms, control flow, and reusable functions.",
     "Prata"),
    ("ouro", "TP", "2024-03-29", "JavaScript 1 — Trilha Ouro", "JavaScript 1 — Gold Track",
     "Desafios de lógica combinando condicionais, laços e manipulação de dados em JS.",
     "Logic challenges combining conditionals, loops, and JS data handling.",
     "Ouro"),
    ("at", "AT", "2024-04-01", "JavaScript 1 — Assessment (AT)", "JavaScript 1 — Assessment (AT)",
     "Avaliação prática com 16 problemas integrando variáveis, controle de fluxo, funções e DOM.",
     "Assessment covering 16 problems integrating variables, control flow, functions, and DOM.",
     "AT"),
]

for grp_slug, atype, dt, t_pt, t_en, o_pt, o_en, folder in js1_groups:
    exs = build_exercises(
        f"js1-{grp_slug}.json",
        f"/demos/2024/js1/{folder}",
        "Exercício", "Exercise",
        "Lógica JavaScript executada diretamente no navegador via script isolado.",
        "JavaScript logic executed directly in the browser via an isolated script.",
        ["JavaScript", "Logic"],
    )
    write_work({
        "id": f"2024-e1-js1-{grp_slug}",
        "year": 2024,
        "term": "24E1",
        "block": {"pt": "Fundamentos da Computação e Web", "en": "Computing & Web Foundations"},
        "discipline": {"pt": "Programação Web com JavaScript 1", "en": "Web Programming with JavaScript 1"},
        "kind": "playground",
        "assessmentType": atype,
        "date": dt,
        "dateSource": "pdf",
        "repoName": "Infnet-JavaScript_1",
        "repoUrl": "https://github.com/Phoenix7290/Infnet-JavaScript_1",
        "title": {"pt": f"{t_pt} ({len(exs)} itens)", "en": f"{t_en} ({len(exs)} items)"},
        "objective": {"pt": o_pt, "en": o_en},
        "learned": {
            "pt": "Consolidou raciocínio lógico em JS sem frameworks. Hoje eu evitaria prompt/alert usando formulários HTML acessíveis e testes unitários em Vitest.",
            "en": "Built core algorithmic thinking in vanilla JS. Today I would replace prompt/alert dialogs with accessible forms and Vitest unit tests.",
        },
        "stack": ["JavaScript ES6+", "HTML5"],
        "demoStatus": "live-browser",
        "demoEntryUrl": exs[0]["demoUrl"] if exs else "",
        "codeIndexUrl": f"/code-index/2024/js1-{grp_slug}.json",
        "supportsMobileToggle": True,
        "exercises": exs,
    })

write_work({
    "id": "2024-e1-carreiras",
    "year": 2024,
    "term": "24E1",
    "block": {"pt": "Planejamento Acadêmico e Profissional", "en": "Academic & Career Planning"},
    "discipline": {"pt": "Planejamento de Curso e Carreira", "en": "Course & Career Planning"},
    "kind": "case-study",
    "assessmentType": "AT",
    "date": "2024-04-01",
    "dateSource": "pdf",
    "repoName": "Infnet-Library",
    "repoUrl": "https://github.com/Phoenix7290/Infnet-Library",
    "title": {
        "pt": "Planejamento de Carreira, Matriz SWOT e Posicionamento Tech",
        "en": "Career Planning, SWOT Analysis & Tech Positioning",
    },
    "objective": {
        "pt": "Síntese dos TPs 1–3 e AT de Planejamento de Carreira: mapeamento de área de atuação em Engenharia de Software, matriz SWOT pessoal, plano de ação e estruturação de LinkedIn/portfólio.",
        "en": "Synthesis of Career Planning TPs 1–3 and AT: Software Engineering career focus, personal SWOT analysis, action roadmap, and LinkedIn/portfolio structuring.",
    },
    "learned": {
        "pt": "Documentar metas logo no primeiro trimestre criou clareza para escolher projetos extras (bots, React, segurança) alinhados ao portfólio.",
        "en": "Documenting goals in the first term provided clear direction for side projects and portfolio-oriented engineering choices.",
    },
    "stack": ["Career Strategy", "SWOT", "Technical Portfolio"],
    "demoStatus": "cataloged",
    "supportsMobileToggle": False,
    "exercises": [],
})

# ---------------------------------------------------------------------------
# 24E2 — Term 2 (Apr–Jun 2024)
# ---------------------------------------------------------------------------
write_work({
    "id": "2024-e2-bot-discord-ia",
    "year": 2024,
    "term": "24E2",
    "block": {"pt": "Projeto Extracurricular Acadêmico", "en": "Academic Side Project"},
    "discipline": {"pt": "Integração Node.js & APIs de IA", "en": "Node.js & AI API Integration"},
    "kind": "case-study",
    "assessmentType": "PB",
    "date": "2024-04-16",
    "dateSource": "git",
    "repoName": "Bot-Discord_IA-INFNET",
    "repoUrl": "https://github.com/Phoenix7290/Bot-Discord_IA-INFNET",
    "title": {
        "pt": "Bot-Discord IA Infnet — Assistente no Discord via Node.js",
        "en": "Bot-Discord IA Infnet — Discord AI Assistant in Node.js",
    },
    "objective": {
        "pt": "Bot de Discord em JavaScript/Node.js desenvolvido no primeiro semestre para consultas rápidas via integração com API da OpenAI.",
        "en": "Node.js Discord bot built during the first semester for quick conversational queries via OpenAI API integration.",
    },
    "learned": {
        "pt": "Primeiro contato prático com integração assíncrona de APIs REST externas e variáveis de ambiente fora do navegador.",
        "en": "First hands-on integration with external REST APIs and server-side environment variables outside the browser.",
    },
    "stack": ["Node.js", "Discord.js", "JavaScript", "OpenAI API"],
    "demoStatus": "cataloged",
    "supportsMobileToggle": False,
    "exercises": [],
})

js2_groups = [
    ("tp1", "TP", "2024-05-06", "JavaScript 2 — TP1", "JavaScript 2 — TP1",
     "Arrays, métodos de iteração e manipulação de listas em JavaScript.",
     "Arrays, iteration methods, and list manipulation in JavaScript.",
     "TP1"),
    ("tp2", "TP", "2024-05-20", "JavaScript 2 — TP2", "JavaScript 2 — TP2",
     "Objetos literais, arrow functions, callbacks e transformações map/filter/reduce.",
     "Object literals, arrow functions, callbacks, and map/filter/reduce pipelines.",
     "TP2"),
    ("tp3", "TP", "2024-06-03", "JavaScript 2 — TP3", "JavaScript 2 — TP3",
     "Modularização de funções, tratamento de erros e manipulação avançada de estruturas.",
     "Function modularization, error handling, and compound data structures.",
     "TP3"),
    ("prata", "TP", "2024-06-07", "JavaScript 2 — Trilha Prata", "JavaScript 2 — Silver Track",
     "Exercícios de reforço com arrays, objetos e funções de alta ordem.",
     "Reinforcement labs with arrays, objects, and higher-order functions.",
     "Prata"),
    ("ouro", "TP", "2024-06-12", "JavaScript 2 — Trilha Ouro", "JavaScript 2 — Gold Track",
     "Desafios avançados de lógica funcional e composição de coleções.",
     "Advanced functional logic and collection composition challenges.",
     "Ouro"),
    ("at", "AT", "2024-06-17", "JavaScript 2 — Assessment (AT)", "JavaScript 2 — Assessment (AT)",
     "Avaliação final de JavaScript 2 com 16 questões sobre arrays, objetos, strings e funções.",
     "Final JavaScript 2 assessment covering 16 tasks on arrays, objects, strings, and functions.",
     "AT"),
]

for grp_slug, atype, dt, t_pt, t_en, o_pt, o_en, folder in js2_groups:
    exs = build_exercises(
        f"js2-{grp_slug}.json",
        f"/demos/2024/js2/{folder}",
        "Exercício", "Exercise",
        "Resolução de algoritmos e manipulação de estruturas JavaScript no navegador.",
        "Algorithm and JavaScript data structure solution running in the browser.",
        ["JavaScript", "Functional JS"],
    )
    write_work({
        "id": f"2024-e2-js2-{grp_slug}",
        "year": 2024,
        "term": "24E2",
        "block": {"pt": "Fundamentos da Computação e Web", "en": "Computing & Web Foundations"},
        "discipline": {"pt": "Programação Web com JavaScript 2", "en": "Web Programming with JavaScript 2"},
        "kind": "playground",
        "assessmentType": atype,
        "date": dt,
        "dateSource": "pdf",
        "repoName": "Infnet-JavaScript_2",
        "repoUrl": "https://github.com/Phoenix7290/Infnet-JavaScript_2",
        "title": {"pt": f"{t_pt} ({len(exs)} itens)", "en": f"{t_en} ({len(exs)} items)"},
        "objective": {"pt": o_pt, "en": o_en},
        "learned": {
            "pt": "Transição para estilo funcional (map/filter/reduce), que serviu de base direta para o React no semestre seguinte.",
            "en": "Transition to functional patterns (map/filter/reduce), which directly prepared the ground for React in the next term.",
        },
        "stack": ["JavaScript ES6+", "HOF", "Arrays & Objects"],
        "demoStatus": "live-browser",
        "demoEntryUrl": exs[0]["demoUrl"] if exs else "",
        "codeIndexUrl": f"/code-index/2024/js2-{grp_slug}.json",
        "supportsMobileToggle": True,
        "exercises": exs,
    })

inter_groups = [
    ("tp1", "TP", "2024-05-06", "Interatividade Web — TP1", "Web Interactivity — TP1",
     "Seleção de elementos do DOM, alteração dinâmica de atributos/conteúdo e troca de imagens.",
     "DOM element selection, dynamic attribute/content updates, and image swapping.",
     "TP1"),
    ("tp2", "TP", "2024-05-20", "Interatividade Web — TP2", "Web Interactivity — TP2",
     "Event listeners, manipulação de classes CSS em runtime, modais e menus interativos.",
     "Event listeners, runtime CSS class toggling, modals, and interactive menus.",
     "TP2"),
    ("tp3", "TP", "2024-06-03", "Interatividade Web — TP3", "Web Interactivity — TP3",
     "Validação de formulários no cliente, eventos de teclado/mouse e componentes dinâmicos.",
     "Client-side form validation, keyboard/mouse events, and dynamic UI widgets.",
     "TP3"),
    ("prata", "TP", "2024-06-10", "Interatividade Web — Trilha Prata", "Web Interactivity — Silver Track",
     "Exercícios práticos de manipulação de eventos e atualização reativa de interface sem biblioteca externa.",
     "Hands-on event handling and reactive UI updates without external libraries.",
     "Prata"),
    ("ouro", "TP", "2024-06-14", "Interatividade Web — Trilha Ouro", "Web Interactivity — Gold Track",
     "Desafios completos de interatividade combinando DOM, estado local e CSS.",
     "Full interactivity challenges combining DOM APIs, local state, and CSS.",
     "Ouro"),
    ("at", "AT", "2024-06-18", "Interatividade Web — Assessment (AT)", "Web Interactivity — Assessment (AT)",
     "Avaliação prática com 15 interfaces interativas em DOM puro, eventos e validação.",
     "Practical assessment featuring 15 interactive vanilla DOM, event, and validation tasks.",
     "AT"),
]

for grp_slug, atype, dt, t_pt, t_en, o_pt, o_en, folder in inter_groups:
    exs = build_exercises(
        f"interatividade-web-{grp_slug}.json",
        f"/demos/2024/interatividade-web/{folder}",
        "Exercício", "Exercise",
        "Manipulação direta do DOM e tratamento de eventos em JavaScript puro.",
        "Direct DOM manipulation and event handling in vanilla JavaScript.",
        ["DOM", "Events", "JavaScript"],
    )
    write_work({
        "id": f"2024-e2-interatividade-{grp_slug}",
        "year": 2024,
        "term": "24E2",
        "block": {"pt": "Fundamentos da Computação e Web", "en": "Computing & Web Foundations"},
        "discipline": {"pt": "Interatividade em Páginas Web", "en": "Web Page Interactivity"},
        "kind": "playground",
        "assessmentType": atype,
        "date": dt,
        "dateSource": "pdf",
        "repoName": "Infnet-Interatividade_Web",
        "repoUrl": "https://github.com/Phoenix7290/Infnet-Interatividade_Web",
        "title": {"pt": f"{t_pt} ({len(exs)} itens)", "en": f"{t_en} ({len(exs)} items)"},
        "objective": {"pt": o_pt, "en": o_en},
        "learned": {
            "pt": "Entender o custo e a mecânica de manipular o DOM imperativamente explica por que frameworks declarativos (React) existem.",
            "en": "Understanding imperative DOM manipulation mechanics makes the value proposition of declarative frameworks (React) crystal clear.",
        },
        "stack": ["DOM API", "JavaScript", "HTML5", "CSS3"],
        "demoStatus": "live-browser",
        "demoEntryUrl": exs[0]["demoUrl"] if exs else "",
        "codeIndexUrl": f"/code-index/2024/interatividade-web-{grp_slug}.json",
        "supportsMobileToggle": True,
        "exercises": exs,
    })

write_work({
    "id": "2024-e2-pb-semestre1",
    "year": 2024,
    "term": "24E2",
    "block": {"pt": "Projeto de Bloco: Fundamentos", "en": "Block Project: Web Foundations"},
    "discipline": {"pt": "Projeto de Bloco (1º Semestre)", "en": "Block Project (1st Semester)"},
    "kind": "case-study",
    "assessmentType": "PB",
    "date": "2024-06-10",
    "dateSource": "pdf",
    "repoName": "Infnet-Interatividade_Web",
    "repoUrl": "https://github.com/Phoenix7290/Infnet-Interatividade_Web",
    "title": {
        "pt": "Projeto de Bloco 24E1–24E2 — Integração HTML, CSS, JS e DOM",
        "en": "Block Project 24E1–24E2 — HTML, CSS, JS & DOM Integration",
    },
    "objective": {
        "pt": "Consolidação dos TPs 1–5 e Assessment do 1º semestre integrando estrutura semântica, lógica de repetição em JavaScript e manipulação dinâmica do DOM.",
        "en": "Consolidation of 1st-semester TPs 1–5 and Assessment uniting semantic markup, JS iteration logic, and dynamic DOM manipulation.",
    },
    "learned": {
        "pt": "Fechou o ciclo de fundamentos web com entrega incremental em 5 marcos ao longo de março a junho de 2024.",
        "en": "Closed the web foundations cycle through 5 incremental milestones from March to June 2024.",
    },
    "stack": ["HTML5", "CSS3", "JavaScript", "DOM"],
    "demoStatus": "cataloged",
    "supportsMobileToggle": False,
    "exercises": [],
})

# ---------------------------------------------------------------------------
# 24E3 — Term 3 (Jul–Sep 2024)
# ---------------------------------------------------------------------------
for tp_num, dt in [("TP1", "2024-09-05"), ("TP2", "2024-09-16"), ("TP3", "2024-09-26")]:
    slug = tp_num.lower()
    exs = build_exercises(
        f"mobile-first-{slug}.json",
        f"/demos/2024/mobile-first/src/{tp_num}",
        "Tarefa", "Task",
        "Layout responsivo pensado inicialmente para telas móveis, com media queries, Flexbox e CSS Grid.",
        "Responsive layout designed mobile-first using media queries, Flexbox, and CSS Grid.",
        ["Mobile-First", "CSS", "Responsive"],
    )
    write_work({
        "id": f"2024-e3-mobile-first-{slug}",
        "year": 2024,
        "term": "24E3",
        "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
        "discipline": {"pt": "Mobile-First UI com React", "en": "Mobile-First UI with React"},
        "kind": "playground",
        "assessmentType": "TP",
        "date": dt,
        "dateSource": "git",
        "repoName": "TP-Mobile_First",
        "repoUrl": "https://github.com/Phoenix7290/TP-Mobile_First",
        "title": {"pt": f"Mobile-First UI — {tp_num} ({len(exs)} itens)", "en": f"Mobile-First UI — {tp_num} ({len(exs)} items)"},
        "objective": {
            "pt": f"Interfaces responsivas progressivas no {tp_num}, usando seletores mobile-first, menus colapsáveis e bibliotecas UI (Chakra/Bootstrap/Styled Components).",
            "en": f"Progressive responsive interfaces in {tp_num}, applying mobile-first breakpoints, collapsible drawers, and UI libraries.",
        },
        "learned": {
            "pt": "Use o seletor Mobile/Tablet/Desktop acima do preview para testar a quebra de layout em 375px vs 100%.",
            "en": "Use the Mobile/Tablet/Desktop viewport switcher above the preview to verify breakpoints at 375px vs full width.",
        },
        "stack": ["React", "CSS Modules", "Flexbox / Grid", "Chakra UI"],
        "demoStatus": "live-browser",
        "demoEntryUrl": exs[0]["demoUrl"] if exs else "",
        "codeIndexUrl": f"/code-index/2024/mobile-first-{slug}.json",
        "supportsMobileToggle": True,
        "exercises": exs,
    })

mf_at_exs = build_exercises(
    "mobile-first-at-at.json",
    "/demos/2024/mobile-first-at/src/AT",
    "Questão", "Task",
    "Componente responsivo de avaliação utilizando MUI, Styled Components e design mobile-first.",
    "Assessment responsive component built with Material UI, Styled Components, and mobile-first breakpoints.",
    ["Mobile-First", "MUI", "Styled Components"],
)
write_work({
    "id": "2024-e3-mobile-first-at",
    "year": 2024,
    "term": "24E3",
    "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
    "discipline": {"pt": "Mobile-First UI com React", "en": "Mobile-First UI with React"},
    "kind": "playground",
    "assessmentType": "AT",
    "date": "2024-09-27",
    "dateSource": "git",
    "repoName": "AT-Mobile_First",
    "repoUrl": "https://github.com/Phoenix7290/AT-Mobile_First",
    "title": {"pt": f"Mobile-First UI — Assessment ({len(mf_at_exs)} itens)", "en": f"Mobile-First UI — Assessment ({len(mf_at_exs)} items)"},
    "objective": {
        "pt": "Avaliação de UI responsiva com 16 componentes interativos (menus laterais, cards adaptativos, quiz e formulários) usando Material UI e Styled Components.",
        "en": "Responsive UI assessment featuring 16 interactive components (drawers, adaptive cards, quiz, forms) built with Material UI and Styled Components.",
    },
    "learned": {
        "pt": "Combinar Material UI com Styled Components resolveu rápido o prazo, mas hoje eu manteria apenas um sistema de estilização (Tailwind ou MUI theme) para evitar bundle inchado.",
        "en": "Mixing Material UI and Styled Components worked for delivery speed, though today I would standardize on a single styling layer to keep bundle sizes lean.",
    },
    "stack": ["React", "Material UI", "Styled Components", "Vite"],
    "demoStatus": "live-browser",
    "demoEntryUrl": mf_at_exs[0]["demoUrl"] if mf_at_exs else "",
    "codeIndexUrl": "/code-index/2024/mobile-first-at-at.json",
    "supportsMobileToggle": True,
    "exercises": mf_at_exs,
})

for tp_num, dt, o_pt, o_en in [
    ("TP1", "2024-09-02",
     "Transição de pipelines JS (filter, find, reduce) para componentes funcionais React e props.",
     "Transitioning from JS array pipelines (filter, find, reduce) to functional React components and props."),
    ("TP2", "2024-09-14",
     "Estado com useState, renderização condicional, listas e modularização de componentes em Vite.",
     "Component state with useState, conditional rendering, dynamic lists, and Vite modularization."),
    ("TP3", "2024-09-26",
     "Hooks de efeito (useEffect), formulários controlados, Formik + Yup e consumo de dados externos.",
     "Side effects with useEffect, controlled forms, Formik + Yup validation, and external data fetching."),
]:
    slug = tp_num.lower()
    exs = build_exercises(
        f"react-fundamentos-{slug}.json",
        f"/demos/2024/react-fundamentos/src/{tp_num}",
        "Exercício", "Exercise",
        "Componente React compilado via Vite multi-entry com código-fonte inspecionável.",
        "React component compiled via multi-entry Vite build with inspectable source code.",
        ["React", "Vite"],
    )
    write_work({
        "id": f"2024-e3-react-fundamentos-{slug}",
        "year": 2024,
        "term": "24E3",
        "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
        "discipline": {"pt": "Fundamentos de React", "en": "React Fundamentals"},
        "kind": "playground",
        "assessmentType": "TP",
        "date": dt,
        "dateSource": "git",
        "repoName": "TP-Fundamentos_React",
        "repoUrl": "https://github.com/Phoenix7290/TP-Fundamentos_React",
        "title": {"pt": f"Fundamentos de React — {tp_num} ({len(exs)} itens)", "en": f"React Fundamentals — {tp_num} ({len(exs)} items)"},
        "objective": {"pt": o_pt, "en": o_en},
        "learned": {
            "pt": "Construir cada questão como sub-app Vite independente permitiu manter todas funcionando sem conflito de estado global.",
            "en": "Structuring each task as a multi-entry Vite sub-app kept every exercise isolated without shared state collisions.",
        },
        "stack": ["React 18", "Vite", "Formik", "Yup"],
        "demoStatus": "live-browser",
        "demoEntryUrl": exs[0]["demoUrl"] if exs else "",
        "codeIndexUrl": f"/code-index/2024/react-fundamentos-{slug}.json",
        "supportsMobileToggle": True,
        "exercises": exs,
    })

write_work({
    "id": "2024-e3-elysium-hotel-at",
    "year": 2024,
    "term": "24E3",
    "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
    "discipline": {"pt": "Fundamentos de React", "en": "React Fundamentals"},
    "kind": "case-study",
    "assessmentType": "AT",
    "date": "2024-09-26",
    "dateSource": "git",
    "repoName": "Elysium-Hotel",
    "repoUrl": "https://github.com/Phoenix7290/Elysium-Hotel",
    "title": {
        "pt": "Elysium Hotel — Catálogo CRUD em React e LocalStorage",
        "en": "Elysium Hotel — React CRUD Catalog & LocalStorage",
    },
    "objective": {
        "pt": "Aplicação completa de gestão de hotéis com criação via modal, edição, exclusão, favoritos, página de detalhes por rota e persistência em LocalStorage.",
        "en": "Full hotel catalog app featuring modal creation, editing, deletion, favorites, route-based detail views, and LocalStorage persistence.",
    },
    "learned": {
        "pt": "100% client-side sem segredos externos. No build de demo, trocamos BrowserRouter por HashRouter para navegação perfeita dentro do iframe.",
        "en": "100% client-side with zero external secrets. In the demo build, BrowserRouter is swapped for HashRouter so deep links work cleanly inside the iframe.",
    },
    "stack": ["React", "React Router", "Tailwind CSS", "Vite", "LocalStorage"],
    "demoStatus": "live-browser",
    "demoEntryUrl": "/demos/2024/elysium-hotel/index.html",
    "codeIndexUrl": "/code-index/2024/elysium-hotel.json",
    "supportsMobileToggle": True,
    "exercises": [],
})

# ---------------------------------------------------------------------------
# 24E4 — Term 4 (Oct–Dec 2024)
# ---------------------------------------------------------------------------
rn_bundle = json.load(open(os.path.join(CODE_DIR, "react-native-tps.json"))) if os.path.exists(os.path.join(CODE_DIR, "react-native-tps.json")) else {}
rn_exs = []
for key in sorted(rn_bundle.keys()):
    rn_exs.append({
        "id": key,
        "label": {"pt": key.replace("/", " · "), "en": key.replace("/", " · ")},
        "objective": {
            "pt": "Tela React Native compilada para Web via Expo; navegue pelas abas TP1/TP2/TP3 no preview acima e inspecione o TypeScript na aba Código-fonte.",
            "en": "React Native screen exported to Web via Expo; switch between TP1/TP2/TP3 tabs in the live app and inspect the TypeScript file in Source code.",
        },
        "demoUrl": "/demos/2024/react-native/index.html",
        "tags": ["React Native", "Expo", "TypeScript"],
    })

write_work({
    "id": "2024-e4-react-native-tps",
    "year": 2024,
    "term": "24E4",
    "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
    "discipline": {"pt": "Desenvolvimento Mobile com React Native", "en": "Mobile Development with React Native"},
    "kind": "playground",
    "assessmentType": "TP",
    "date": "2024-12-03",
    "dateSource": "git",
    "repoName": "TP-React_Native",
    "repoUrl": "https://github.com/Phoenix7290/TP-React_Native",
    "title": {
        "pt": f"React Native & Expo — TP1 a TP3 ({len(rn_exs)} Telas)",
        "en": f"React Native & Expo — TP1 to TP3 ({len(rn_exs)} Screens)",
    },
    "objective": {
        "pt": "Aplicativo Expo unificado com Bottom Tabs + Stack contendo 48 telas progressivas: botões, Pressable, Flexbox mobile, FlatList, formulários e chamadas assíncronas.",
        "en": "Unified Expo app with Bottom Tabs + Stack housing 48 progressive screens: touch targets, mobile Flexbox, FlatList, forms, and async requests.",
    },
    "learned": {
        "pt": "Compilar React Native para Web com baseUrl configurada provou portabilidade dos componentes, exigindo cuidado apenas com APIs nativas específicas de hardware.",
        "en": "Exporting React Native to Web with configured baseUrl proved component portability while highlighting native-only API boundaries.",
    },
    "stack": ["React Native", "Expo", "TypeScript", "React Navigation", "react-native-web"],
    "demoStatus": "live-browser",
    "demoEntryUrl": "/demos/2024/react-native/index.html",
    "codeIndexUrl": "/code-index/2024/react-native-tps.json",
    "supportsMobileToggle": True,
    "exercises": rn_exs,
})

standalone_24e4 = [
    {
        "id": "2024-e4-gitdash-at",
        "term": "24E4",
        "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
        "discipline": {"pt": "Desenvolvimento Mobile com React Native", "en": "Mobile Development with React Native"},
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2024-12-10",
        "dateSource": "git",
        "repoName": "GitDash",
        "repoUrl": "https://github.com/Phoenix7290/GitDash",
        "title": {"pt": "GitDash — Explorador de Repositórios e Issues do GitHub", "en": "GitDash — GitHub Repository & Issues Explorer"},
        "objective": {
            "pt": "Aplicativo Expo/React Native integrado à API pública do GitHub para consultar perfil de usuários, repositórios paginados e detalhes de issues.",
            "en": "Expo/React Native app integrating with the public GitHub REST API to browse user profiles, paginated repositories, and issue details.",
        },
        "learned": {
            "pt": "APIs públicas sem token sofrem rate limit de 60 req/h por IP; em produção, um cache simples na borda evita bloqueios durante picos.",
            "en": "Unauthenticated public APIs hit a 60 req/hr IP cap; in production, a lightweight edge cache prevents throttling spikes.",
        },
        "stack": ["React Native", "Expo", "Axios", "GitHub REST API"],
        "demoStatus": "live-browser",
        "demoEntryUrl": "/demos/2024/gitdash/index.html",
        "codeIndexUrl": "/code-index/2024/gitdash.json",
    },
    {
        "id": "2024-e4-finance-manager-at",
        "term": "24E4",
        "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
        "discipline": {"pt": "Desenvolvimento Mobile com React Native", "en": "Mobile Development with React Native"},
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2024-12-10",
        "dateSource": "git",
        "repoName": "Finance-Manager",
        "repoUrl": "https://github.com/Phoenix7290/Finance-Manager",
        "title": {"pt": "Finance Manager — Controle Financeiro Mobile", "en": "Finance Manager — Mobile Expense Tracker"},
        "objective": {
            "pt": "Aplicativo móvel em Expo para registro de despesas e receitas, filtros por categoria/data, seletor de datas e feedback visual com Lottie.",
            "en": "Expo mobile app for tracking expenses and income with category/date filters, date pickers, and Lottie animations.",
        },
        "learned": {
            "pt": "Validou uso de bibliotecas nativas multiplataforma no Expo Web sem depender de backend externo.",
            "en": "Validated cross-platform UI packages on Expo Web with zero external backend dependencies.",
        },
        "stack": ["React Native", "Expo", "React Navigation", "Lottie"],
        "demoStatus": "live-browser",
        "demoEntryUrl": "/demos/2024/finance-manager/index.html",
        "codeIndexUrl": "/code-index/2024/finance-manager.json",
    },
    {
        "id": "2024-e4-nasa-images-at",
        "term": "24E4",
        "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
        "discipline": {"pt": "Desenvolvimento Mobile com React Native", "en": "Mobile Development with React Native"},
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2024-12-10",
        "dateSource": "git",
        "repoName": "NASA-Images",
        "repoUrl": "https://github.com/Phoenix7290/NASA-Images",
        "title": {"pt": "NASA Images — Busca no Acervo Espacial", "en": "NASA Images — Space Archive Explorer"},
        "objective": {
            "pt": "App mobile conectado à API pública NASA Image and Video Library para pesquisa de missões espaciais e visualização de metadados.",
            "en": "Mobile app connected to the public NASA Image and Video Library API for searching missions and viewing media metadata.",
        },
        "learned": {
            "pt": "Ótimo caso de consumo de API pública aberta sem necessidade de chave ou proxy.",
            "en": "Clean example of consuming an open public media API without key management overhead.",
        },
        "stack": ["React Native", "Expo", "NASA Images API", "Stack Navigation"],
        "demoStatus": "live-browser",
        "demoEntryUrl": "/demos/2024/nasa-images/index.html",
        "codeIndexUrl": "/code-index/2024/nasa-images.json",
    },
    {
        "id": "2024-e4-baby-track-at",
        "term": "24E4",
        "block": {"pt": "Desenvolvimento Front-End com Frameworks", "en": "Front-End Development with Frameworks"},
        "discipline": {"pt": "Desenvolvimento Web com React", "en": "Web Development with React"},
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2024-12-10",
        "dateSource": "git",
        "repoName": "Baby-Track",
        "repoUrl": "https://github.com/Phoenix7290/Baby-Track",
        "title": {"pt": "BabyTrack — Monitoramento de Rotina de Bebês (TPs + AT)", "en": "BabyTrack — Infant Care Tracker (TPs + AT)"},
        "objective": {
            "pt": "Webapp TypeScript com Material UI, SASS, i18next, Context API e registro de sono, alimentação e trocas — construído de forma incremental ao longo dos TPs 1–3 e AT.",
            "en": "TypeScript webapp using Material UI, SASS, i18next, and Context API to log feeding, sleep, and diaper routines across TPs 1–3 and AT.",
        },
        "learned": {
            "pt": "No build público da biblioteca, substituímos o cliente Supabase por um mock em LocalStorage para o demo rodar sem expor URL/chaves e sem falhar se o projeto pausar.",
            "en": "In the public archive build, the Supabase client is backed by a LocalStorage mock so the demo works immediately without exposing project credentials or breaking on paused tiers.",
        },
        "stack": ["React", "TypeScript", "Material UI", "SASS", "i18next", "Supabase (Mock Demo)"],
        "demoStatus": "planned-api-proxy",
        "demoEntryUrl": "/demos/2024/baby-track/index.html",
        "codeIndexUrl": "/code-index/2024/baby-track.json",
    },
    {
        "id": "2024-e4-reelcine-web",
        "term": "24E4",
        "block": {"pt": "Projeto de Bloco: Front-End com Frameworks", "en": "Block Project: Front-End with Frameworks"},
        "discipline": {"pt": "Projeto de Bloco (2º Semestre)", "en": "Block Project (2nd Semester)"},
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2024-12-16",
        "dateSource": "git",
        "repoName": "ReelCine",
        "repoUrl": "https://github.com/Phoenix7290/ReelCine",
        "title": {"pt": "ReelCine Web — Catálogo de Filmes e Séries", "en": "ReelCine Web — Movie & TV Catalog"},
        "objective": {
            "pt": "Aplicação web React com React Router, Tailwind, Jest e i18next para busca, detalhes de títulos e listagem de filmes/séries originalmente integrada ao TMDB.",
            "en": "React web application with React Router, Tailwind, Jest, and i18next for browsing and searching movies/TV shows originally backed by TMDB.",
        },
        "learned": {
            "pt": "Variáveis VITE_* vão para o bundle público. Para evitar exposição da chave TMDB no demo estático, este preview usa dataset mockado seguro (ou proxy no servidor em produção).",
            "en": "VITE_* env vars are bundled into client JS. To avoid leaking the TMDB key in static builds, this preview runs on a safe mock catalog (with a BFF proxy pattern planned for live mode).",
        },
        "stack": ["React", "Vite", "Tailwind CSS", "i18next", "Jest", "TMDB Mock"],
        "demoStatus": "planned-api-proxy",
        "demoEntryUrl": "/demos/2024/reelcine/index.html",
        "codeIndexUrl": "/code-index/2024/reelcine.json",
    },
    {
        "id": "2024-e4-app-reelcine-pb",
        "term": "24E4",
        "block": {"pt": "Projeto de Bloco: Front-End com Frameworks", "en": "Block Project: Front-End with Frameworks"},
        "discipline": {"pt": "Projeto de Bloco (2º Semestre)", "en": "Block Project (2nd Semester)"},
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2024-12-17",
        "dateSource": "git",
        "repoName": "App-ReelCine",
        "repoUrl": "https://github.com/Phoenix7290/App-ReelCine",
        "title": {"pt": "App-ReelCine — Projeto Integrador Mobile & Scrum (PB)", "en": "App-ReelCine — Mobile Capstone & Scrum (PB)"},
        "objective": {
            "pt": "Projeto de Bloco completo (TPs 1–5 + AT + app Expo Mobile): planejamento ágil com Scrum, histórias de usuário, prototipação responsiva e versão mobile com catálogo mockado seguro.",
            "en": "Full Block Project (TPs 1–5 + AT + Expo Mobile app): Agile Scrum planning, user stories, responsive architecture, and mobile showcase using safe mocked catalog data.",
        },
        "learned": {
            "pt": "Uniu gestão ágil (artefatos Scrum, sprints e user stories documentados nos 5 marcos do PB) com entrega dupla Web e Mobile.",
            "en": "Combined Agile Scrum planning (sprints, artifacts, and user stories across 5 PB milestones) with dual Web and Mobile deliverables.",
        },
        "stack": ["React Native", "Expo", "Scrum", "TMDB Mock", "AsyncStorage"],
        "demoStatus": "planned-api-proxy",
        "demoEntryUrl": "/demos/2024/app-reelcine/index.html",
        "codeIndexUrl": "/code-index/2024/app-reelcine.json",
    },
]

for item in standalone_24e4:
    item["year"] = 2024
    item["supportsMobileToggle"] = True
    item["exercises"] = []
    write_work(item)

print("Generated", len(os.listdir(WORKS_DIR)), "work JSON entries in", WORKS_DIR)
