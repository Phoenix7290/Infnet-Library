#!/usr/bin/env python3
"""Generate the 2026 (26E1-26E4) catalog JSON files from verified repos, ZAP scans, notebooks, and reports."""

import json
import os
import shutil
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
WORKS_DIR = ROOT_DIR / "src" / "content" / "works" / "2026"

if WORKS_DIR.exists():
    shutil.rmtree(WORKS_DIR)
WORKS_DIR.mkdir(parents=True, exist_ok=True)


def ltext(pt: str, en: str) -> dict[str, str]:
    return {"pt": pt, "en": en}


def load_zap_counts(path: str) -> dict[str, int]:
    p = Path(path)
    if not p.is_file():
        return {"high": 0, "medium": 0, "low": 0, "info": 0}
    data = json.loads(p.read_text(errors="replace"))
    counts = {"high": 0, "medium": 0, "low": 0, "info": 0}
    code_map = {"3": "high", "2": "medium", "1": "low", "0": "info"}
    for site in data.get("site", []):
        for alert in site.get("alerts", []):
            key = code_map.get(str(alert.get("riskcode", "0")), "info")
            counts[key] += 1
    return counts


MEDSYNC_ZAP_BASE = load_zap_counts("/home/ryanslx/code/medsync-api/docs/owasp_zap_baseline.json")
MEDSYNC_ZAP_AFTER = load_zap_counts("/home/ryanslx/code/medsync-api/docs/owasp_zap_after.json")
PB_ZAP_AFTER = load_zap_counts("/home/ryanslx/code/Caua_Guilherme_Gustavo_Marcos/zap/zap_report.json")


BLOCK_CS = ltext(
    "Bloco Ciência da Computação",
    "Computer Science Track",
)
BLOCK_AI_SEC = ltext(
    "Bloco Dados, AppSec, IA & Pentest",
    "Data, AppSec, AI & Pentest Track",
)


WORKS = [
    # =========================================================================
    # 26E1-26E2 — Ciência da Computação
    # =========================================================================
    {
        "id": "2026-26e1-tp-algoritmos",
        "year": 2026,
        "term": "26E1",
        "block": BLOCK_CS,
        "discipline": ltext("Algoritmos e Estruturas de Dados", "Algorithms & Data Structures"),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2026-03-16",
        "dateSource": "git",
        "repoName": "Algoritmo",
        "repoUrl": "https://github.com/Phoenix7290/Algoritmo",
        "title": ltext(
            "Laboratórios de Algoritmos — Busca, Ordenação e Recursão (TP1–TP3)",
            "Algorithm Labs — Search, Sorting & Recursion (TP1–TP3)",
        ),
        "objective": ltext(
            "Implementar algoritmos clássicos de busca, ordenação, pilhas/filas e recursão em Python com foco em medição empírica de desempenho e complexidade assintótica.",
            "Implement classic search, sorting, stack/queue, and recursion algorithms in Python with emphasis on empirical performance measurement and asymptotic complexity.",
        ),
        "learned": ltext(
            "Separação prática entre crescimento linear, logarítmico e quadrático em experimentos controlados e documentação estruturada em Markdown por exercício.",
            "Practical distinction between linear, logarithmic, and quadratic growth in controlled experiments, paired with structured per-exercise Markdown notes.",
        ),
        "stack": ["Python 3", "Big-O", "Sorting", "Recursion"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/algoritmo-tp.json",
        "supportsMobileToggle": False,
        "codeRunner": {"language": "python"},
        "exercises": [
            {
                "id": "tp1",
                "label": ltext("TP1 · Fundamentos e Complexidade", "TP1 · Foundations & Complexity"),
                "objective": ltext(
                    "Série de 10 exercícios analisando crescimento de tempo e implementações básicas em Python.",
                    "Series of 10 exercises analyzing runtime growth and foundational Python implementations.",
                ),
                "tags": ["Python", "Big-O"],
            },
            {
                "id": "tp2",
                "label": ltext("TP2 · Busca e Ordenação", "TP2 · Search & Sorting"),
                "objective": ltext(
                    "Implementações comparativas de algoritmos de ordenação e tabelas de desempenho.",
                    "Comparative implementations of sorting algorithms and performance notes.",
                ),
                "tags": ["Sorting", "Search"],
            },
            {
                "id": "tp3",
                "label": ltext("TP3 · Estruturas Lineares e Recursão", "TP3 · Linear Structures & Recursion"),
                "objective": ltext(
                    "Exercícios progressivos consolidando estruturas de dados lineares e decomposição recursiva.",
                    "Progressive exercises consolidating linear data structures and recursive decomposition.",
                ),
                "tags": ["Recursion", "Data Structures"],
            },
        ],
    },
    {
        "id": "2026-26e1-at-algoritmos",
        "year": 2026,
        "term": "26E1",
        "block": BLOCK_CS,
        "discipline": ltext("Algoritmos e Estruturas de Dados", "Algorithms & Data Structures"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-04-05",
        "dateSource": "git",
        "repoName": "Algoritmo-AT",
        "repoUrl": "https://github.com/Phoenix7290/Algoritmo-AT",
        "title": ltext(
            "Assessment de Algoritmos — Análise Assintótica e Estruturas (Q1–Q8)",
            "Algorithms Assessment — Asymptotic Analysis & Data Structures (Q1–Q8)",
        ),
        "objective": ltext(
            "Resolver 8 problemas independentes em Python combinando busca binária, ordenação, hash tables, pilhas/filas e análise formal de complexidade temporal e espacial.",
            "Solve 8 standalone Python problems combining binary search, sorting, hash tables, stacks/queues, and formal time/space complexity analysis.",
        ),
        "learned": ltext(
            "Escolha consciente da estrutura adequada ao gargalo (lookup O(1) vs ordenação O(n log n)) validada com casos de teste reproduzíveis.",
            "Deliberate selection of the right data structure for each bottleneck (O(1) lookup vs O(n log n) sorting) validated with reproducible tests.",
        ),
        "stack": ["Python 3", "Algorithms", "Big-O", "Complexity Analysis"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/algoritmo-at.json",
        "supportsMobileToggle": False,
        "codeRunner": {"language": "python"},
        "reportSections": [
            {
                "id": "complexity-summary",
                "title": ltext("Resumo de Complexidade e Abordagens", "Complexity & Approach Summary"),
                "summary": ltext(
                    "As 8 questões do AT priorizam legibilidade modular e análise explícita de melhor, médio e pior caso.",
                    "All 8 AT questions emphasize modular readability and explicit best/average/worst-case complexity analysis.",
                ),
                "metrics": [
                    {"label": ltext("Questões", "Problems"), "value": "8"},
                    {"label": ltext("Linguagem", "Language"), "value": "Python 3"},
                    {"label": ltext("Execução Browser", "Browser Runner"), "value": "Opt-in"},
                ],
                "highlights": [
                    ltext("Comparação direta de custos O(n), O(n log n) e O(n²) em entradas crescentes.", "Direct comparison of O(n), O(n log n), and O(n²) costs on growing inputs."),
                    ltext("Código portável compatível com execução isolada via sandbox Python no RPi5.", "Portable code compatible with isolated execution on the RPi5 Python sandbox."),
                ],
            }
        ],
    },
    {
        "id": "2026-26e1-at-linux-so",
        "year": 2026,
        "term": "26E1",
        "block": BLOCK_CS,
        "discipline": ltext("Sistemas Operacionais com Linux e Python", "Operating Systems with Linux & Python"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-04-03",
        "dateSource": "git",
        "repoName": "Linux-AT",
        "repoUrl": "https://github.com/Phoenix7290/Linux-AT",
        "title": ltext(
            "SO com Linux e Python — Simulação Monte Carlo Containerizada",
            "Linux OS & Python — Containerized Monte Carlo Simulation",
        ),
        "objective": ltext(
            "Consolidar processos, threads, logs e empacotamento Linux via Docker/Compose em uma simulação Monte Carlo em Python com persistência de logs.",
            "Consolidate Linux processes, threads, logging, and Docker/Compose packaging through a Python Monte Carlo simulation with persisted logs.",
        ),
        "learned": ltext(
            "Isolamento de execução em container Linux leve com mapeamento de volumes para logs persistentes e reprodutibilidade do ambiente via compose.yml.",
            "Isolating execution inside a lightweight Linux container with mounted volumes for persistent logs and reproducible orchestration via compose.yml.",
        ),
        "stack": ["Linux", "Python 3", "Docker", "Docker Compose"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/linux-so.json",
        "supportsMobileToggle": False,
        "erDiagrams": [
            {
                "id": "linux-at-arch",
                "kind": "architecture",
                "label": ltext("Arquitetura de Execução (Container & Logs)", "Execution Architecture (Container & Logs)"),
                "description": ltext(
                    "Fluxo da simulação Monte Carlo empacotada em Docker com volume local de logs.",
                    "Docker-packaged Monte Carlo simulation flow with a mounted local log volume.",
                ),
                "mermaid": """flowchart LR
    Host["Host Linux / Compose"] --> Container["Python Container (monte_carlo.py)"]
    Container --> Sim["Simulação CPU-bound"]
    Sim --> Log["Volume Bind: ./logs/montecarlo.log"]""",
            }
        ],
        "reportSections": [
            {
                "id": "so-progression",
                "title": ltext("Evolução TP1–TP3 até o AT Containerizado", "Progression from TP1–TP3 to Containerized AT"),
                "summary": ltext(
                    "Cobertura prática de administração Linux (usuários, permissões, processos, systemd/cron) culminando na execução isolada via Docker.",
                    "Practical Linux administration (users, permissions, processes, systemd/cron) culminating in isolated Docker execution.",
                ),
                "metrics": [
                    {"label": ltext("Artefatos AT", "AT Artifacts"), "value": "Python + Dockerfile + Compose"},
                    {"label": ltext("Observabilidade", "Observability"), "value": "montecarlo.log"},
                ],
                "highlights": [
                    ltext("Separação entre imagem imutável e saída de logs em volume montado.", "Separation between immutable image and persisted log output via bind volume."),
                    ltext("Práticas de reprodutibilidade com Dockerfile enxuto.", "Reproducible environment setup via minimal Dockerfile."),
                ],
            }
        ],
    },
    {
        "id": "2026-26e2-tp-algoritmos-avancados",
        "year": 2026,
        "term": "26E2",
        "block": BLOCK_CS,
        "discipline": ltext(
            "Estruturas de Dados e Algoritmos Avançados",
            "Advanced Data Structures & Algorithms",
        ),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2026-06-16",
        "dateSource": "git",
        "repoName": "TP-Algoritmos_Dados",
        "repoUrl": "https://github.com/Phoenix7290/TP-Algoritmos_Dados",
        "title": ltext(
            "Heaps, Árvores e Grafos — Laboratórios Avançados (TP1–TP3)",
            "Heaps, Trees & Graphs — Advanced Labs (TP1–TP3)",
        ),
        "objective": ltext(
            "Implementar estruturas não-lineares avançadas (Max-Heap binária, build_heap de Floyd, top-k, árvores/tries e grafos) com instrumentação de métricas.",
            "Implement advanced non-linear structures (binary Max-Heap, Floyd build_heap, top-k, trees/tries, and graphs) with instrumented benchmarks.",
        ),
        "learned": ltext(
            "Validação invariante de heaps (is_valid_heap), custo O(n) de build_heap versus inserções sucessivas O(n log n) e uso eficiente de prioridades.",
            "Heap invariant verification (is_valid_heap), O(n) build_heap vs O(n log n) repeated insertion costs, and efficient priority-queue design.",
        ),
        "stack": ["Python 3", "Binary Heap", "Graphs", "Benchmarks"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/algoritmos-avancados-tp.json",
        "supportsMobileToggle": False,
        "codeRunner": {"language": "python"},
        "exercises": [
            {
                "id": "tp1",
                "label": ltext("TP1 · Binary Heap & Floyd Build-Heap", "TP1 · Binary Heap & Floyd Build-Heap"),
                "objective": ltext(
                    "Operações insert, extract_max, sift_down, delete, validação estrutural e top-k.",
                    "insert, extract_max, sift_down, delete, structural validation, and top-k operations.",
                ),
                "tags": ["Heap", "Priority Queue"],
            },
            {
                "id": "tp2",
                "label": ltext("TP2 · Tries & Árvores", "TP2 · Tries & Trees"),
                "objective": ltext(
                    "Estruturas de busca por prefixo e percursos balanceados em Python.",
                    "Prefix lookup structures and balanced tree traversals in Python.",
                ),
                "tags": ["Trees", "Trie"],
            },
            {
                "id": "tp3",
                "label": ltext("TP3 · Grafos & Caminhos", "TP3 · Graphs & Paths"),
                "objective": ltext(
                    "Representação por lista de adjacência e algoritmos de busca/otimização.",
                    "Adjacency-list representations and graph search/optimization algorithms.",
                ),
                "tags": ["Graphs", "Optimization"],
            },
        ],
    },
    {
        "id": "2026-26e2-at-algoritmos-avancados",
        "year": 2026,
        "term": "26E2",
        "block": BLOCK_CS,
        "discipline": ltext(
            "Estruturas de Dados e Algoritmos Avançados",
            "Advanced Data Structures & Algorithms",
        ),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-06-20",
        "dateSource": "git",
        "repoName": "AT-Algoritmos_Dados",
        "repoUrl": "https://github.com/Phoenix7290/AT-Algoritmos_Dados",
        "title": ltext(
            "AT Algoritmos Avançados — Agendador, Trie, Rede de Fibra & Roteamento (Q1–Q6)",
            "Advanced Algorithms AT — Scheduler, Trie, Fiber Network & Routing (Q1–Q6)",
        ),
        "objective": ltext(
            "Aplicar estruturas avançadas a problemas de engenharia reais: agendador com heap (Q1), autocomplete com Trie (Q2), MST em rede de fibra (Q3), grafo de microsserviços (Q4) e roteamento de entregas (Q5).",
            "Apply advanced data structures to real engineering scenarios: heap scheduler (Q1), Trie autocomplete (Q2), fiber-network MST (Q3), microservice graph (Q4), and delivery routing (Q5).",
        ),
        "learned": ltext(
            "Mapeamento direto entre teoria de grafos/árvores e decisões de arquitetura distribuída e otimização de infraestrutura.",
            "Mapping graph and tree theory directly onto distributed architecture decisions and infrastructure optimization.",
        ),
        "stack": ["Python 3", "Heap", "Trie", "MST", "Graphs"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/algoritmos-avancados-at.json",
        "supportsMobileToggle": False,
        "codeRunner": {"language": "python"},
        "erDiagrams": [
            {
                "id": "adv-alg-map",
                "kind": "architecture",
                "label": ltext("Mapa de Problemas & Estruturas (Q1–Q5)", "Problem-to-Structure Map (Q1–Q5)"),
                "mermaid": """flowchart TD
    Q1["Q1 · Agendador"] --> Heap["Binary Heap (Prioridade)"]
    Q2["Q2 · Autocomplete"] --> Trie["Trie (Prefixos)"]
    Q3["Q3 · Rede de Fibra"] --> MST["Grafo / Árvore Geradora Mínima"]
    Q4["Q4 · Microsserviços"] --> DAG["Grafo de Dependências"]
    Q5["Q5 · Rota Entregador"] --> SP["Caminho Mínimo / Heurística"]""",
            }
        ],
        "reportSections": [
            {
                "id": "adv-summary",
                "title": ltext("Cobertura das 6 Questões", "Coverage of All 6 Problems"),
                "summary": ltext(
                    "Cada módulo isola uma estrutura clássica em um cenário concreto com análise crítica documentada em Q6.md.",
                    "Each module isolates a classic structure inside a concrete engineering scenario with critical analysis in Q6.md.",
                ),
                "metrics": [
                    {"label": ltext("Módulos Python", "Python Modules"), "value": "6"},
                    {"label": ltext("Estruturas", "Structures"), "value": "Heap · Trie · Graph"},
                ],
                "highlights": [
                    ltext("Q3 inclui modelagem de rede de fibra ótica e visualização gráfica gerada no repositório.", "Q3 includes optical fiber network modeling and a generated graph visualization."),
                    ltext("Q4 analisa acoplamento e propagação em grafo de microsserviços.", "Q4 analyzes coupling and failure propagation in a microservice graph."),
                ],
            }
        ],
    },
    {
        "id": "2026-26e2-tp-linux-redes",
        "year": 2026,
        "term": "26E2",
        "block": BLOCK_CS,
        "discipline": ltext(
            "Programação Distribuída com Redes usando Linux e Python",
            "Distributed Network Programming with Linux & Python",
        ),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-06-16",
        "dateSource": "git",
        "repoName": "TP-Linux_Redes",
        "repoUrl": "https://github.com/Phoenix7290/TP-Linux_Redes",
        "title": ltext(
            "Redes Linux & Python — Runbooks OSI, IPv4/IPv6, Sockets e DNS (TP1–TP3)",
            "Linux & Python Networking — OSI Runbooks, IPv4/IPv6, Sockets & DNS (TP1–TP3)",
        ),
        "objective": ltext(
            "Documentar e validar operações de rede em Linux (rotas, IPv4/IPv6, DNS, DHCP, portas TCP/UDP, forwarding e OpenSSL) em runbooks reproduzíveis e scripts Python.",
            "Document and validate Linux networking operations (routing, IPv4/IPv6, DNS, DHCP, TCP/UDP sockets, forwarding, and OpenSSL) via reproducible runbooks and Python scripts.",
        ),
        "learned": ltext(
            "Diagnóstico sistemático camada por camada (ip link, ip route, ss -tulpen, getent, openssl) e configuração segura de serviços de rede.",
            "Systematic layer-by-layer diagnostics (ip link, ip route, ss -tulpen, getent, openssl) and secure configuration of networked services.",
        ),
        "stack": ["Linux", "Networking", "IPv4/IPv6", "TCP/UDP", "Python 3"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/linux-redes.json",
        "supportsMobileToggle": False,
        "erDiagrams": [
            {
                "id": "net-seq",
                "kind": "sequence",
                "label": ltext("Fluxo de Diagnóstico e Resolução (DNS → TCP → TLS)", "Diagnostic & Handshake Flow (DNS → TCP → TLS)"),
                "mermaid": """sequenceDiagram
    participant C as Cliente Linux
    participant DNS as /etc/hosts & DNS
    participant S as Serviço TCP (ss)
    C->>DNS: getent hosts <target>
    DNS-->>C: IPv4 / IPv6
    C->>S: TCP 3-Way Handshake
    S-->>C: SYN-ACK / ACK
    C->>S: OpenSSL TLS Handshake
    S-->>C: Certificado & Canal Seguro""",
            }
        ],
        "exercises": [
            {
                "id": "tp1",
                "label": ltext("TP1 · Runbooks Camadas OSI, IPv4/IPv6 & Roteamento", "TP1 · OSI Layer, IPv4/IPv6 & Routing Runbooks"),
                "objective": ltext(
                    "12 runbooks cobrindo ip route, IPv6, DNS/hosts, DHCP, portas TCP e checklist de comissionamento.",
                    "12 runbooks covering ip route, IPv6, DNS/hosts, DHCP, TCP ports, and commissioning checklists.",
                ),
                "tags": ["Linux", "IPv4/IPv6", "DNS"],
            },
            {
                "id": "tp2",
                "label": ltext("TP2 · Sockets e Comunicação Cliente-Servidor", "TP2 · Sockets & Client-Server Communication"),
                "objective": ltext(
                    "Laboratórios práticos de comunicação distribuída e inspeção de tráfego.",
                    "Practical labs on distributed communication and traffic inspection.",
                ),
                "tags": ["Sockets", "Python"],
            },
            {
                "id": "tp3",
                "label": ltext("TP3 · Serviços de Rede & Segurança TLS", "TP3 · Network Services & TLS Security"),
                "objective": ltext(
                    "Validação de serviços distribuídos, troubleshooting e testes com OpenSSL.",
                    "Validation of distributed services, troubleshooting, and OpenSSL verification.",
                ),
                "tags": ["TLS", "OpenSSL", "Distributed"],
            },
        ],
    },
    {
        "id": "2026-26e2-pb-ciencia-computacao",
        "year": 2026,
        "term": "26E2",
        "block": BLOCK_CS,
        "discipline": ltext(
            "Projeto de Bloco: Ciência da Computação",
            "Block Project: Computer Science",
        ),
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2026-06-21",
        "dateSource": "git",
        "repoName": "Ciencia-da-Computacao",
        "repoUrl": "https://github.com/Phoenix7290/Ciencia-da-Computacao",
        "title": ltext(
            "PB Ciência da Computação — Algoritmos, C, OpenMP & Concorrência (TP1–TP5)",
            "CS Block Project — Algorithms, C, OpenMP & Concurrency (TP1–TP5)",
        ),
        "objective": ltext(
            "Integrar fundamentos de algoritmos, estruturas de dados, programação de baixo nível em C, paralelismo com OpenMP e I/O assíncrono em Python ao longo de 5 entregas incrementais.",
            "Integrate algorithms, data structures, low-level C programming, OpenMP parallelism, and Python async I/O across 5 incremental milestones.",
        ),
        "learned": ltext(
            "Trade-offs reais entre concorrência I/O-bound (asyncio) e paralelismo CPU-bound (OpenMP em C), além de gerenciamento manual de memória e Makefile.",
            "Real trade-offs between I/O-bound concurrency (asyncio) and CPU-bound parallelism (OpenMP in C), alongside manual memory management and Makefiles.",
        ),
        "stack": ["Python 3", "C", "OpenMP", "AsyncIO", "Data Structures"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/pb-ciencia-computacao.json",
        "supportsMobileToggle": False,
        "erDiagrams": [
            {
                "id": "pb-cs-arch",
                "kind": "architecture",
                "label": ltext("Arquitetura Incremental do Projeto de Bloco", "Block Project Incremental Architecture"),
                "mermaid": """flowchart LR
    TP1["TP1 · Algoritmos & Benchmarks"] --> TP2["TP2 · AsyncIO / OpenMP / Quickselect"]
    TP2 --> TP3["TP3 · C & Makefile / Dicionário"]
    TP3 --> TP4["TP4 · Estruturas Avançadas"]
    TP4 --> TP5["TP5 · Consolidação Final"]""",
            }
        ],
        "reportSections": [
            {
                "id": "pb-cs-summary",
                "title": ltext("Destaques Técnicos (TP1–TP5)", "Technical Highlights (TP1–TP5)"),
                "summary": ltext(
                    "Projeto multidisciplinar unindo performance em C/OpenMP, estruturas duplamente encadeadas, recursão e benchmarking de ordenação/seleção.",
                    "Multidisciplinary project combining C/OpenMP performance, doubly linked lists, recursion, and sorting/selection benchmarks.",
                ),
                "metrics": [
                    {"label": ltext("Entregas", "Milestones"), "value": "TP1–TP5"},
                    {"label": ltext("Linguagens", "Languages"), "value": "Python + C"},
                    {"label": ltext("Paralelismo", "Parallelism"), "value": "OpenMP + asyncio"},
                ],
                "highlights": [
                    ltext("Benchmarks empíricos de Quicksort e Quickselect em Python.", "Empirical Quicksort and Quickselect benchmarks in Python."),
                    ltext("Uso de OpenMP em C para processamento paralelo CPU-bound e asyncio para downloads concorrentes.", "OpenMP in C for CPU-bound parallelism and asyncio for concurrent downloads."),
                ],
            }
        ],
    },

    # =========================================================================
    # 26E3-26E4 — Dados, AppSec, IA & Pentest
    # =========================================================================
    {
        "id": "2026-26e3-at-eda-estatistica",
        "year": 2026,
        "term": "26E3",
        "block": BLOCK_AI_SEC,
        "discipline": ltext(
            "Estatística Aplicada e Análise Exploratória de Dados",
            "Applied Statistics & Exploratory Data Analysis",
        ),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-08-05",
        "dateSource": "git",
        "repoName": "EDA-PB",
        "repoUrl": "https://github.com/Phoenix7290/EDA-PB",
        "title": ltext(
            "Estatística Aplicada & EDA — Notebook Interativo com Gráficos (DR1 AT)",
            "Applied Statistics & EDA — Interactive Notebook with Plots (DR1 AT)",
        ),
        "objective": ltext(
            "Conduzir análise exploratória e inferência estatística completa em Jupyter Notebook, cobrindo limpeza, distribuições, correlações, testes de hipóteses e visualização clara.",
            "Conduct end-to-end exploratory data analysis and statistical inference in Jupyter Notebook, covering data cleaning, distributions, correlations, hypothesis tests, and clear visualizations.",
        ),
        "learned": ltext(
            "Combinação de diagnóstico estatístico rigoroso (média vs mediana, outliers, p-valor) com visualizações interpretáveis exportadas estaticamente para o navegador.",
            "Pairing rigorous statistical diagnostics (mean vs median, outliers, p-values) with interpretable plots statically exported for browser inspection.",
        ),
        "stack": ["Python 3", "Jupyter", "Pandas", "Matplotlib", "Statistics"],
        "demoStatus": "cataloged",
        "notebookUrl": "/notebooks/2026/eda-estatistica-at.json",
        "supportsMobileToggle": False,
        "reportSections": [
            {
                "id": "eda-overview",
                "title": ltext("Cobertura DR1 (TP1–TP3 + AT)", "DR1 Coverage (TP1–TP3 + AT)"),
                "summary": ltext(
                    "O notebook do AT consolida 65 células de código/análise e 5 gráficos estáticos extraídos diretamente da execução final.",
                    "The AT notebook consolidates 65 code/markdown cells and 5 static plots extracted directly from the final executed output.",
                ),
                "metrics": [
                    {"label": ltext("Células no AT", "AT Cells"), "value": "65"},
                    {"label": ltext("Gráficos Extraídos", "Extracted Plots"), "value": "5 PNG"},
                    {"label": ltext("Notebooks DR1", "DR1 Notebooks"), "value": "TP1–TP3 + AT"},
                ],
                "highlights": [
                    ltext("Renderização 100% estática e segura (sem dangerouslySetInnerHTML).", "100% static and safe rendering (no dangerouslySetInnerHTML)."),
                    ltext("Filtro de células All/Code e cópia rápida de trechos Python.", "All/Code cell filter and one-click Python snippet copying."),
                ],
            }
        ],
    },
    {
        "id": "2026-26e3-tp-desenvolvimento-seguro",
        "year": 2026,
        "term": "26E3",
        "block": BLOCK_AI_SEC,
        "discipline": ltext(
            "Desenvolvimento Seguro de Aplicações Web",
            "Secure Web Application Development",
        ),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2026-09-19",
        "dateSource": "git",
        "repoName": "Desenvolvimento_Seguro-TP",
        "repoUrl": "https://github.com/Phoenix7290/Desenvolvimento_Seguro-TP",
        "title": ltext(
            "eventos-api — FastAPI Segura com JWT, RBAC, Ownership & SlowAPI (TP1–TP3)",
            "eventos-api — Hardened FastAPI with JWT, RBAC, Ownership & SlowAPI (TP1–TP3)",
        ),
        "objective": ltext(
            "Projetar e endurecer uma API REST de eventos em FastAPI com SQLModel, validação Pydantic (extra='forbid'), autenticação JWT/OAuth2, controle de acesso por ownership e rate limiting.",
            "Design and harden a FastAPI events REST API with SQLModel, Pydantic validation (extra='forbid'), JWT/OAuth2 auth, ownership-based access control, and rate limiting.",
        ),
        "learned": ltext(
            "Evolução incremental de segurança entre TP1, TP2 e TP3: modelagem de ameaças com DFD, mitigação de BOLA/BFLA, CORS restritivo e proteção contra força bruta.",
            "Incremental security hardening from TP1 to TP3: DFD threat modeling, BOLA/BFLA mitigation, restrictive CORS, and brute-force rate limiting.",
        ),
        "stack": ["FastAPI", "Python 3", "SQLModel", "JWT/OAuth2", "SlowAPI", "AppSec"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/desenvolvimento-seguro-tp.json",
        "supportsMobileToggle": False,
        "erDiagrams": [
            {
                "id": "eventos-dfd",
                "kind": "dfd",
                "label": ltext("DFD Simplificado — eventos-api", "Simplified DFD — eventos-api"),
                "mermaid": """flowchart LR
    User["Cliente Web / API"] -->|"HTTPS + JWT"| Gate["FastAPI Router + SlowAPI"]
    Gate --> Auth["Auth / RBAC / Ownership"]
    Auth --> DB["SQLModel (Queries Parametrizadas)"]
    Auth --> Templates["Jinja2 Auto-Escape"]""",
            }
        ],
        "securityReport": {
            "scope": ltext(
                "Aplicação educacional local eventos-api (TP1–TP3). Análise defensiva com foco em OWASP API Security Top 10.",
                "Local educational application eventos-api (TP1–TP3). Defensive analysis aligned with OWASP API Security Top 10.",
            ),
            "methodology": ["OWASP API Top 10", "DFD / STRIDE", "Code Review", "SlowAPI"],
            "findings": [
                {
                    "id": "EVT-01",
                    "title": ltext("Controle de Ownership em Eventos e Inscrições", "Ownership Enforcement on Events & Registrations"),
                    "severity": "high",
                    "category": "API1:2023 BOLA",
                    "status": "fixed",
                    "endpoint": "/events/{id}, /inscricoes/{id}",
                    "impact": ltext(
                        "Sem verificação explícita de proprietário, usuários poderiam alterar ou cancelar registros de terceiros.",
                        "Without explicit owner checks, users could modify or cancel third-party records.",
                    ),
                    "remediation": ltext(
                        "Dependencies centralizadas require_event_owner e require_inscricao_owner aplicadas nas rotas mutáveis.",
                        "Centralized require_event_owner and require_inscricao_owner dependencies applied to mutating routes.",
                    ),
                },
                {
                    "id": "EVT-02",
                    "title": ltext("Restrição de Campos Extras (Mass Assignment)", "Extra Field Restriction (Mass Assignment)"),
                    "severity": "medium",
                    "category": "API3:2023 BOPLA",
                    "status": "fixed",
                    "endpoint": "POST/PUT /events",
                    "impact": ltext(
                        "Campos não declarados no payload poderiam sobrescrever atributos internos de domínio.",
                        "Undeclared payload fields could overwrite internal domain attributes.",
                    ),
                    "remediation": ltext(
                        "Schemas Pydantic configurados com extra='forbid' e DTOs públicos dedicados.",
                        "Pydantic schemas configured with extra='forbid' and dedicated public DTOs.",
                    ),
                },
            ],
        },
    },
    {
        "id": "2026-26e3-at-medsync-api",
        "year": 2026,
        "term": "26E3",
        "block": BLOCK_AI_SEC,
        "discipline": ltext(
            "Desenvolvimento Seguro de Aplicações Web",
            "Secure Web Application Development",
        ),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-10-04",
        "dateSource": "git",
        "repoName": "medsync-api",
        "repoUrl": "https://github.com/Phoenix7290/medsync-api",
        "title": ltext(
            "MedSync API — Capstone AppSec, DevSecOps, OWASP ZAP & Live Demo",
            "MedSync API — AppSec Capstone, DevSecOps, OWASP ZAP & Live Demo",
        ),
        "objective": ltext(
            "Construir e auditar uma API REST de agendamento médico (LGPD / OWASP API Top 10) com JWT, MFA TOTP (RFC 6238), OAuth2 Client Credentials, pipeline DevSecOps (Bandit, pip-audit, pytest) e scan DAST autenticado com OWASP ZAP.",
            "Build and audit a healthcare scheduling REST API (LGPD / OWASP API Top 10) featuring JWT, TOTP MFA (RFC 6238), OAuth2 Client Credentials, a DevSecOps CI gate (Bandit, pip-audit, pytest), and authenticated OWASP ZAP DAST scans.",
        ),
        "learned": ltext(
            "Scanners SAST/SCA não detectam falhas de autorização/autenticação — testes de regressão derivados do threat model STRIDE são o gate mais valioso; cabeçalhos CORP e Cache-Control: no-store eliminaram alertas reais do ZAP.",
            "SAST/SCA scanners miss authz/authn logic flaws — threat-model-derived regression tests are the highest-value CI gate; CORP and Cache-Control: no-store resolved real ZAP alerts.",
        ),
        "stack": [
            "FastAPI",
            "Python 3.12",
            "SQLModel",
            "JWT + TOTP MFA",
            "OWASP ZAP",
            "Bandit / pip-audit",
            "Docker",
        ],
        "demoStatus": "live-browser",
        "codeIndexUrl": "/code-index/2026/medsync-api.json",
        "supportsMobileToggle": False,
        "testSummary": {
            "runner": "pytest",
            "total": 63,
            "passed": 63,
            "failed": 0,
            "note": ltext(
                "Suíte de regressão cobrindo BOLA, BFLA, Stored XSS, MFA TOTP, OAuth2 M2M, headers ZAP 90004/10049 e auditoria OpenAPI.",
                "Regression suite covering BOLA, BFLA, Stored XSS, TOTP MFA, OAuth2 M2M, ZAP 90004/10049 headers, and OpenAPI audit.",
            ),
        },
        "endpoints": [
            {
                "method": "GET",
                "path": "/",
                "statusCode": 200,
                "description": ltext(
                    "Healthcheck público da API retornando status e versão.",
                    "Public API healthcheck returning status and version.",
                ),
                "sampleResponse": '{\n  "status": "online",\n  "service": "MedSync API",\n  "version": "1.0.0",\n  "docs_url": "/docs"\n}',
            },
            {
                "method": "POST",
                "path": "/auth/token",
                "statusCode": 200,
                "description": ltext(
                    "Emite JWT HS256 (fluxo senha ou client_credentials M2M para laboratório).",
                    "Issues HS256 JWT (password flow or M2M client_credentials for labs).",
                ),
                "samplePayload": 'username=dr_roberto&password=<DEMO_PASSWORD>',
                "sampleResponse": '{\n  "access_token": "<REDACTED_JWT>",\n  "token_type": "bearer"\n}',
            },
            {
                "method": "GET",
                "path": "/appointments/",
                "statusCode": 200,
                "description": ltext(
                    "Lista consultas filtradas pelo CRM do médico autenticado (proteção BOLA).",
                    "Lists appointments filtered by the authenticated doctor's CRM (BOLA protection).",
                ),
                "sampleResponse": '[\n  {\n    "id": 1,\n    "doctor_crm": "CRM-SP-12345",\n    "specialty": "Cardiologia",\n    "status": "scheduled"\n  }\n]',
            },
            {
                "method": "GET",
                "path": "/recepcao/agenda?data=2026-10-10&limit=50&offset=0",
                "statusCode": 200,
                "description": ltext(
                    "Agenda HTML paginada com Jinja2 auto-escape, restrita a recepção e admin.",
                    "Paginated HTML schedule with Jinja2 auto-escape, restricted to reception and admin.",
                ),
                "sampleResponse": "<!-- HTML renderizado com Content-Security-Policy & Cache-Control: no-store -->",
            },
        ],
        "erDiagrams": [
            {
                "id": "medsync-dfd",
                "kind": "dfd",
                "label": ltext("DFD — Fronteiras de Confiança (MedSync API)", "DFD — Trust Boundaries (MedSync API)"),
                "mermaid": """flowchart LR
    subgraph External["Zona Externa (Não Confiável)"]
        Doc["Médico / Recepção / Admin"]
        Lab["Parceiro Laboratorial (M2M)"]
    end
    subgraph Edge["Gateway / Middleware"]
        MW["SecurityHeaders + CORS + RateLimit"]
    end
    subgraph Core["Núcleo FastAPI"]
        Auth["JWT HS256 + TOTP MFA + Scopes"]
        Svc["Appointments / Admin / Lab / Web"]
        DB["SQLModel (Queries Parametrizadas)"]
    end
    Doc -->|"HTTPS + Bearer"| MW
    Lab -->|"OAuth2 Client Credentials"| MW
    MW --> Auth --> Svc --> DB""",
            },
            {
                "id": "medsync-er",
                "kind": "er",
                "label": ltext("Modelo Entidade-Relacionamento (MedSync)", "Entity-Relationship Model (MedSync)"),
                "mermaid": """erDiagram
    USER ||--o{ APPOINTMENT : manages
    USER {
        int id PK
        string username
        string role
        string crm
        string password_hash
        string mfa_secret
    }
    APPOINTMENT {
        int id PK
        string patient_name
        string doctor_crm
        string specialty
        string status
        datetime scheduled_at
    }""",
            },
        ],
        "securityReport": {
            "scope": ltext(
                "MedSync API (ambiente local/Docker de laboratório) — auditoria STRIDE, OWASP API Top 10 (2023), SAST (Bandit), SCA (pip-audit) e DAST passivo autenticado (OWASP ZAP).",
                "MedSync API (local/Docker lab environment) — STRIDE audit, OWASP API Top 10 (2023), SAST (Bandit), SCA (pip-audit), and authenticated passive DAST (OWASP ZAP).",
            ),
            "methodology": ["STRIDE", "OWASP API Top 10", "OWASP ZAP", "Bandit", "pip-audit", "pytest"],
            "zapComparison": {
                "tool": "OWASP ZAP",
                "baseline": MEDSYNC_ZAP_BASE,
                "after": MEDSYNC_ZAP_AFTER,
                "note": ltext(
                    "Contagem real extraída de docs/owasp_zap_baseline.json e docs/owasp_zap_after.json. O alerta Low 90004 (CORP header) e o alerta cacheável (10049) foram zerados após hardening.",
                    "Actual counts parsed from docs/owasp_zap_baseline.json and docs/owasp_zap_after.json. Low alert 90004 (CORP header) and cacheable alert (10049) were eliminated after hardening.",
                ),
            },
            "findings": [
                {
                    "id": "V07",
                    "title": ltext("Auto-cadastro com role=admin sem autenticação", "Unauthenticated self-registration with role=admin"),
                    "severity": "critical",
                    "category": "API5:2023 / CVSS 9.8",
                    "status": "fixed",
                    "endpoint": "POST /auth/register",
                    "impact": ltext(
                        "Permitiria escalada total para administrador e comprometimento de dados médicos sob LGPD.",
                        "Would allow full admin escalation and compromise of medical data under LGPD.",
                    ),
                    "remediation": ltext(
                        "Rota restrita a admin com MFA validado; papel partner proibido; extra='forbid'.",
                        "Endpoint restricted to MFA-verified admins; partner role forbidden; extra='forbid'.",
                    ),
                },
                {
                    "id": "V08",
                    "title": ltext("MFA com código estático sem exigir 1º fator", "Static MFA code without requiring first factor"),
                    "severity": "critical",
                    "category": "API2:2023 / CVSS 9.8",
                    "status": "fixed",
                    "endpoint": "POST /auth/mfa/verify",
                    "impact": ltext(
                        "Bypass completo do segundo fator de contas administrativas.",
                        "Complete bypass of the second factor for administrative accounts.",
                    ),
                    "remediation": ltext(
                        "Implementado TOTP (RFC 6238) por usuário exigindo token válido do 1º fator + rate limit dedicado.",
                        "Implemented per-user TOTP (RFC 6238) requiring a valid first-factor token plus dedicated rate limiting.",
                    ),
                },
                {
                    "id": "V12",
                    "title": ltext("Segredos hardcoded / defaults inseguros", "Hardcoded secrets / insecure defaults"),
                    "severity": "critical",
                    "category": "API8:2023 / CVSS 9.8",
                    "status": "fixed",
                    "endpoint": "app/core/config.py",
                    "impact": ltext(
                        "Quem acessasse o código poderia forjar tokens JWT para qualquer papel.",
                        "Anyone with repository access could forge JWT tokens for any role.",
                    ),
                    "remediation": ltext(
                        "BaseSettings sem valores padrão para segredos, exigindo SECRET_KEY ≥ 32 chars via ambiente.",
                        "BaseSettings with no secret defaults, enforcing SECRET_KEY ≥ 32 chars from environment.",
                    ),
                },
                {
                    "id": "V03",
                    "title": ltext("Stored XSS no nome do paciente na agenda HTML", "Stored XSS via patient name in HTML schedule"),
                    "severity": "critical",
                    "category": "A03:2021 / CVSS 9.3",
                    "status": "fixed",
                    "endpoint": "GET /recepcao/agenda",
                    "impact": ltext(
                        "Execução de script arbitrário na sessão de recepcionistas ou médicos.",
                        "Arbitrary script execution inside receptionist or doctor sessions.",
                    ),
                    "remediation": ltext(
                        "Whitelist regex no Pydantic + auto-escape Jinja2 + CSP estrita sem script-src unsafe.",
                        "Pydantic regex whitelist + Jinja2 auto-escape + strict CSP without unsafe script-src.",
                    ),
                },
                {
                    "id": "ZAP-90004",
                    "title": ltext("Header Cross-Origin-Resource-Policy ausente", "Missing Cross-Origin-Resource-Policy header"),
                    "severity": "low",
                    "category": "ZAP 90004 / API8:2023",
                    "status": "fixed",
                    "endpoint": "/* (middleware global)",
                    "impact": ltext(
                        "Recursos da API poderiam ser expostos a leituras cross-origin no-cors.",
                        "API resources could be exposed to cross-origin no-cors reads.",
                    ),
                    "remediation": ltext(
                        "Adicionado Cross-Origin-Resource-Policy: same-origin e Cache-Control: no-store no SecurityHeadersMiddleware.",
                        "Added Cross-Origin-Resource-Policy: same-origin and Cache-Control: no-store in SecurityHeadersMiddleware.",
                    ),
                },
                {
                    "id": "R1-R5",
                    "title": ltext("Riscos residuais documentados (JWT stateless, CPF, IDs)", "Documented residual risks (stateless JWT, CPF, IDs)"),
                    "severity": "medium",
                    "category": "Architectural Risk",
                    "status": "documented",
                    "impact": ltext(
                        "Tokens stateless não têm revogação imediata; IDs sequenciais permitem enumeração 403 vs 404.",
                        "Stateless tokens lack immediate revocation; sequential IDs allow 403 vs 404 enumeration.",
                    ),
                    "remediation": ltext(
                        "Recomendado uso de UUIDs, 404 uniforme, denylist (jti), cofre de segredos e criptografia de coluna.",
                        "Recommended UUIDs, uniform 404s, jti denylist, secrets vault, and column-level encryption.",
                    ),
                },
            ],
        },
        "reportSections": [
            {
                "id": "devsecops-gate",
                "title": ltext("Pipeline DevSecOps (Security Gate)", "DevSecOps Pipeline (Security Gate)"),
                "summary": ltext(
                    "GitHub Actions bloqueia merges se pip-audit achar CVEs, Bandit achar Medium/High ou qualquer um dos 63 testes pytest falhar.",
                    "GitHub Actions blocks merges if pip-audit reports any CVE, Bandit reports Medium/High, or any of the 63 pytest tests fail.",
                ),
                "metrics": [
                    {"label": ltext("pytest", "pytest"), "value": "63/63 PASS"},
                    {"label": ltext("ZAP Low", "ZAP Low"), "value": f"{MEDSYNC_ZAP_BASE['low']} → {MEDSYNC_ZAP_AFTER['low']}"},
                    {"label": ltext("CVSS Máx. Corrigido", "Max Fixed CVSS"), "value": "9.8"},
                ],
                "highlights": [
                    ltext("13 vulnerabilidades (V01–V13) mapeadas com vetor CVSS v3.1 recalculado.", "13 vulnerabilities (V01–V13) tracked with recalculated CVSS v3.1 vectors."),
                    ltext("Demo ao vivo no Raspberry Pi 5 roda com ENVIRONMENT=development para habilitar Swagger /docs de forma isolada e opt-in.", "Live RPi5 demo runs with ENVIRONMENT=development to keep Swagger /docs enabled in an isolated opt-in sandbox."),
                ],
            }
        ],
        "liveDemo": {
            "url": "https://medsync.marcosryan.com/docs",
            "lazy": True,
            "credentialsHint": ltext(
                "Sandbox demo: usuário dr_roberto ou admin · senha MedSyncDemo2026!",
                "Demo sandbox: username dr_roberto or admin · password MedSyncDemo2026!",
            ),
            "note": ltext(
                "Container FastAPI + SQLite efêmero rodando sob demanda no Raspberry Pi 5 (ARM64). Swagger /docs habilitado exclusivamente para este sandbox educacional.",
                "FastAPI + ephemeral SQLite container running on-demand on Raspberry Pi 5 (ARM64). Swagger /docs is enabled exclusively for this educational sandbox.",
            ),
        },
    },
    {
        "id": "2026-26e4-at-modelagem-preditiva-agentes",
        "year": 2026,
        "term": "26E4",
        "block": BLOCK_AI_SEC,
        "discipline": ltext(
            "Modelagem Preditiva e Construção de Agentes de IA",
            "Predictive Modeling & AI Agent Engineering",
        ),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-12-14",
        "dateSource": "git",
        "repoName": "modelagem-preditiva",
        "repoUrl": "https://github.com/Phoenix7290",
        "title": ltext(
            "Pipeline de Churn + Agente Assíncrono com Saída Estruturada & Memória (DR3)",
            "Churn ML Pipeline + Async Structured-Output Agent with Memory (DR3)",
        ),
        "objective": ltext(
            "Integrar um pipeline completo de classificação de churn (Scikit-Learn) com um agente de IA assíncrono em Python que consome API HTTP, valida saída estruturada, chama tools e mantém memória persistente.",
            "Integrate an end-to-end churn classification pipeline (Scikit-Learn) with an async Python AI agent consuming an HTTP API, validating structured outputs, invoking tools, and persisting memory.",
        ),
        "learned": ltext(
            "Desacoplamento limpo entre modelo preditivo (pipeline_class_churn.py / api_http.py) e orquestração do agente (tool_campos_entrada.py, saida_estruturada_assincrona.py, memoria.py), permitindo fallback offline determinístico.",
            "Clean decoupling between the predictive model (pipeline_class_churn.py / api_http.py) and agent orchestration (tool_campos_entrada.py, saida_estruturada_assincrona.py, memoria.py), enabling deterministic offline fallback.",
        ),
        "stack": ["Python 3", "Scikit-Learn", "Jupyter", "AI Agents", "AsyncIO", "SQLite"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/modelagem-preditiva.json",
        "notebookUrl": "/notebooks/2026/modelagem-preditiva-churn.json",
        "supportsMobileToggle": False,
        "erDiagrams": [
            {
                "id": "mp-agent-arch",
                "kind": "architecture",
                "label": ltext("Arquitetura: Pipeline ML + Agente Assíncrono", "Architecture: ML Pipeline + Async Agent"),
                "mermaid": """flowchart LR
    Data["Telco Churn CSV"] --> Pipe["Scikit-Learn Pipeline"]
    Pipe --> API["api_http.py (Inferência)"]
    User["Consulta do Operador"] --> Agent["agente_api.py (Async)"]
    Agent --> Tool["tool_campos_entrada.py"]
    Tool --> API
    Agent --> Mem["memoria.py (SQLite)"]
    Agent --> Out["Saída Estruturada (JSON Schema)"]""",
            }
        ],
        "reportSections": [
            {
                "id": "mp-progression",
                "title": ltext("Evolução TP1–TP3 até o Sistema Integrado (AT)", "Progression TP1–TP3 to Integrated System (AT)"),
                "summary": ltext(
                    "Do pré-processamento heterogêneo e validação cruzada (TP1–TP2) até agentes assíncronos estruturados (TP3) e sistema integrado com memória (AT).",
                    "From heterogeneous preprocessing and cross-validation (TP1–TP2) to async structured agents (TP3) and memory-backed integration (AT).",
                ),
                "metrics": [
                    {"label": ltext("Notebook Churn", "Churn Notebook"), "value": "24 cells · 7 plots"},
                    {"label": ltext("Modos", "Modes"), "value": "Online + Offline"},
                ],
                "highlights": [
                    ltext("Validação rigorosa de schema nas respostas estruturadas do agente.", "Strict schema validation on structured agent responses."),
                    ltext("Notebook estático renderizado com 7 gráficos extraídos diretamente da execução final.", "Static notebook rendered with 7 plots extracted directly from the final run."),
                ],
            }
        ],
    },
    {
        "id": "2026-26e4-at-pentest-web",
        "year": 2026,
        "term": "26E4",
        "block": BLOCK_AI_SEC,
        "discipline": ltext(
            "Análise de Vulnerabilidades e Pentest Web",
            "Vulnerability Assessment & Web Pentesting",
        ),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2026-12-14",
        "dateSource": "git",
        "repoName": "pentest-web",
        "repoUrl": "https://github.com/Phoenix7290",
        "title": ltext(
            "Capstone Pentest Web (Gray Box) — VAmPI Vulnerável vs. Modo Seguro (DR4 AT)",
            "Web Pentest Capstone (Gray Box) — VAmPI Vulnerable vs. Hardened (DR4 AT)",
        ),
        "objective": ltext(
            "Executar pentest autorizado Gray Box end-to-end em laboratório Docker isolado (VAmPI :5000 vs :5001, WebGoat) seguindo PTES/OWASP WSTG, documentando 8 achados priorizados por CVSS v3.1 e recomendações defensivas.",
            "Execute an authorized Gray Box end-to-end pentest inside an isolated Docker lab (VAmPI :5000 vs :5001, WebGoat) following PTES/OWASP WSTG, documenting 8 CVSS v3.1 findings with defensive remediations.",
        ),
        "learned": ltext(
            "Mesmo em builds 'seguras', falhas residuais críticas permanecem (ex.: _debug sem auth e segredo JWT fraco) se a revisão não cobrir configuração e gestão de segredos além da parametrização ORM.",
            "Even in 'hardened' builds, critical residual flaws persist (e.g., unauthenticated _debug and weak JWT secrets) unless reviews cover configuration and secrets management alongside ORM parameterization.",
        ),
        "stack": ["PTES", "OWASP WSTG", "OWASP API Top 10", "Burp Suite", "OWASP ZAP", "sqlmap", "Docker"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/pentest-web.json",
        "supportsMobileToggle": False,
        "erDiagrams": [
            {
                "id": "pentest-flow",
                "kind": "architecture",
                "label": ltext("Fluxo Metodológico PTES / Laboratório Isolado", "PTES Methodology / Isolated Lab Flow"),
                "mermaid": """flowchart LR
    G["00 · Governança & RoE"] --> R["01 · Recon (Nmap / Gobuster / OpenAPI)"]
    R --> A["02–04 · Auth, BOLA/BFLA & Sessão"]
    A --> I["05–06 · SQLi, Fuzzing & Mass Assignment"]
    I --> Rep["07 · Relatório Técnico CVSS v3.1 & Remediação"]""",
            }
        ],
        "securityReport": {
            "scope": ltext(
                "EScopo estritamente autorizado em laboratório Docker local isolado (VAmPI 127.0.0.1:5000 / :5001, WebGoat :8080 e crAPI nos TPs). Nenhuma credencial real ou alvo externo foi tocado.",
                "Strictly authorized local isolated Docker lab scope (VAmPI 127.0.0.1:5000 / :5001, WebGoat :8080, and crAPI in TPs). No real credentials or external targets were touched.",
            ),
            "methodology": ["PTES", "OWASP WSTG", "OWASP API Top 10", "Gray Box", "CVSS v3.1"],
            "findings": [
                {
                    "id": "VAMPI-01",
                    "title": ltext("Mass Assignment com escalação para admin", "Mass Assignment escalating to admin"),
                    "severity": "critical",
                    "category": "API3:2023 / CVSS 9.8",
                    "status": "mitigated",
                    "endpoint": "POST /users/v1/register",
                    "impact": ltext(
                        "Conta comum obtém flag admin e pode excluir outros usuários na build vulnerável.",
                        "Standard accounts gain the admin flag and can delete other users in the vulnerable build.",
                    ),
                    "evidence": 'POST /users/v1/register\n{"username":"test","password":"<DEMO>","email":"test@lab.local","admin":true}',
                    "remediation": ltext(
                        "Usar DTOs com allowlist explícita e additionalProperties: false; definir admin=False no servidor.",
                        "Use explicit allowlist DTOs with additionalProperties: false; enforce admin=False server-side.",
                    ),
                },
                {
                    "id": "VAMPI-02",
                    "title": ltext("Segredo JWT HS256 trivial e forja de token", "Trivial HS256 JWT secret enabling token forgery"),
                    "severity": "critical",
                    "category": "API2:2023 / CVSS 9.1",
                    "status": "documented",
                    "endpoint": "POST /users/v1/login, GET /me",
                    "impact": ltext(
                        "Quebra offline instantânea permite forjar tokens para sub=admin; persiste em :5001.",
                        "Instant offline cracking allows forging tokens for sub=admin; persists on :5001.",
                    ),
                    "remediation": ltext(
                        "Usar chave aleatória ≥ 256 bits em cofre de segredos ou assinatura assimétrica RS256/ES256.",
                        "Use a random ≥ 256-bit key in a secrets manager or asymmetric RS256/ES256 signing.",
                    ),
                },
                {
                    "id": "VAMPI-03",
                    "title": ltext("BOLA de escrita (troca de senha de terceiros)", "Write BOLA (third-party password reset)"),
                    "severity": "high",
                    "category": "API1:2023 / CVSS 8.8",
                    "status": "mitigated",
                    "endpoint": "PUT /users/v1/{username}/password",
                    "impact": ltext(
                        "Qualquer usuário autenticado podia alterar a senha de outra conta (account takeover).",
                        "Any authenticated user could overwrite another account's password (account takeover).",
                    ),
                    "remediation": ltext(
                        "Validar token.sub == path.username e exigir confirmação da senha atual.",
                        "Verify token.sub == path.username and require current-password confirmation.",
                    ),
                },
                {
                    "id": "VAMPI-04",
                    "title": ltext("Exposição de credenciais em /users/v1/_debug (BFLA)", "Credential exposure on /users/v1/_debug (BFLA)"),
                    "severity": "high",
                    "category": "API5:2023 / CVSS 7.5",
                    "status": "documented",
                    "endpoint": "GET /users/v1/_debug",
                    "impact": ltext(
                        "Dump sem autenticação contendo usuários e senhas em texto claro; persiste em :5001.",
                        "Unauthenticated dump exposing usernames and plaintext passwords; persists on :5001.",
                    ),
                    "remediation": ltext(
                        "Remover rotas _debug em produção e armazenar senhas exclusivamente com Argon2id ou bcrypt.",
                        "Remove _debug routes in production and hash passwords exclusively with Argon2id or bcrypt.",
                    ),
                },
                {
                    "id": "VAMPI-05",
                    "title": ltext("SQL Injection em parâmetro de caminho", "SQL Injection in path parameter"),
                    "severity": "high",
                    "category": "A03:2021 / CVSS 7.5",
                    "status": "mitigated",
                    "endpoint": "GET /users/v1/{username}",
                    "impact": ltext(
                        "Consultas interpoladas permitiam extração UNION das tabelas users e books.",
                        "Interpolated queries allowed UNION-based extraction of users and books tables.",
                    ),
                    "remediation": ltext(
                        "Usar ORM/Prepared Statements parametrizados (validado em :5001) e suprimir stack traces.",
                        "Use parameterized ORM/prepared statements (verified on :5001) and suppress stack traces.",
                    ),
                },
                {
                    "id": "VAMPI-06",
                    "title": ltext("BOLA de leitura e IDOR em livros", "Read BOLA and IDOR on books"),
                    "severity": "medium",
                    "category": "API1:2023 / CVSS 6.5",
                    "status": "mitigated",
                    "endpoint": "GET /books/v1/{title}",
                    "impact": ltext(
                        "Leitura de atributos privados de outros proprietários via títulos previsíveis.",
                        "Reading private attributes of other owners via predictable book titles.",
                    ),
                    "remediation": ltext(
                        "Checar book.owner == token.sub e adotar identificadores opacos (UUID v4).",
                        "Enforce book.owner == token.sub and adopt opaque identifiers (UUID v4).",
                    ),
                },
            ],
        },
        "reportSections": [
            {
                "id": "vampi-compare",
                "title": ltext("Comparativo :5000 (Vulnerável) vs :5001 (Modo Seguro)", "Comparison :5000 (Vulnerable) vs :5001 (Hardened)"),
                "summary": ltext(
                    "Dos 8 achados confirmados em :5000, 4 foram mitigados em :5001, 1 mitigado parcialmente e 2 críticos/altos persistiram.",
                    "Of 8 confirmed findings on :5000, 4 were mitigated on :5001, 1 partially mitigated, and 2 critical/high issues persisted.",
                ),
                "metrics": [
                    {"label": ltext("Achados", "Findings"), "value": "8"},
                    {"label": ltext("Mitigados :5001", "Mitigated :5001"), "value": "4"},
                    {"label": ltext("Residuais", "Residual"), "value": "3"},
                ],
                "highlights": [
                    ltext("Materiais binários (vídeos MP4, zips e certificados CA de lab) foram excluídos do índice público.", "Binary artifacts (MP4 videos, zips, and lab CA certs) were excluded from the public index."),
                    ltext("Todos os PoCs publicados foram sanitizados para fins exclusivamente educacionais/defensivos.", "All published PoCs are sanitized strictly for educational and defensive purposes."),
                ],
            }
        ],
    },
    {
        "id": "2026-26e4-pb-agentes-ia-seguranca",
        "year": 2026,
        "term": "26E4",
        "block": BLOCK_AI_SEC,
        "discipline": ltext(
            "Projeto de Bloco: Análise e Segurança de Agentes de IA",
            "Block Project: AI Agent Analysis & Security",
        ),
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2026-12-15",
        "dateSource": "git",
        "repoName": "Caua_Guilherme_Gustavo_Marcos",
        "repoUrl": "https://github.com/Infnet-MarcosRyan/Caua_Guilherme_Gustavo_Marcos",
        "title": ltext(
            "PB Agentes de IA — FastAPI + ML + Agente + Pentest Adversarial (TP1–TP5)",
            "AI Agents Block Project — FastAPI + ML + Agent + Adversarial Pentest (TP1–TP5)",
        ),
        "objective": ltext(
            "Desenvolver uma API de suporte inteligente (FastAPI, SQLModel, classificador ML e agente com memória/controle de tools) e submetê-la a EDA, scan OWASP ZAP e pentest adversarial cruzado entre equipes.",
            "Build an intelligent support API (FastAPI, SQLModel, ML classifier, and memory/tool-controlled agent) and subject it to EDA, OWASP ZAP scanning, and cross-team adversarial pentesting.",
        ),
        "learned": ltext(
            "Atuar tanto como Blue Team (construindo a API/agente) quanto Red Team (TP4–TP5) evidenciou riscos práticos como oráculos 403/404, middleware SlowAPI não registrado e exposição acidental de Swagger fora de dev.",
            "Acting as both Blue Team (building the API/agent) and Red Team (TP4–TP5) highlighted practical risks like 403/404 oracles, unregistered SlowAPI middleware, and accidental Swagger exposure outside dev.",
        ),
        "stack": [
            "FastAPI",
            "SQLModel",
            "Scikit-Learn",
            "AI Agents",
            "OWASP ZAP",
            "Pentest",
            "Jupyter",
        ],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2026/pb-agentes-ia.json",
        "notebookUrl": "/notebooks/2026/pb-agentes-eda.json",
        "supportsMobileToggle": False,
        "endpoints": [
            {
                "method": "GET",
                "path": "/health",
                "statusCode": 200,
                "description": ltext("Verificação de saúde da API e serviços.", "API and service healthcheck."),
                "sampleResponse": '{\n  "status": "ok"\n}',
            },
            {
                "method": "POST",
                "path": "/predict/classify",
                "statusCode": 201,
                "description": ltext(
                    "Classifica intenção de suporte usando modelo ML local (autenticado).",
                    "Classifies support intent using the local ML model (authenticated).",
                ),
                "samplePayload": '{\n  "text": "Quero cancelar minha assinatura"\n}',
                "sampleResponse": '{\n  "label": "cancelamento",\n  "confidence": 0.91\n}',
            },
        ],
        "erDiagrams": [
            {
                "id": "pb-ai-dfd",
                "kind": "dfd",
                "label": ltext("DFD — Plataforma de Suporte com Agente & ML", "DFD — Support Platform with Agent & ML"),
                "mermaid": """flowchart LR
    Client["Cliente / Equipe Pentest"] -->|"HTTPS + JWT"| API["FastAPI (Auth / Headers / Limiter)"]
    API --> ML["Classificador ML (/predict/classify)"]
    API --> Agent["support_agent.py (Memória & Tools)"]
    API --> DB["SQLite / SQLModel"]
    ZAP["OWASP ZAP / Red Team"] -.->|"Avaliação Autorizada"| API""",
            }
        ],
        "securityReport": {
            "scope": ltext(
                "Pentest adversarial autorizado cruzado entre grupos (TP4–TP5) em ambiente local HTTPS e túnel de teste, complementado por scan passivo OWASP ZAP na própria API do grupo.",
                "Authorized cross-team adversarial pentest (TP4–TP5) on local HTTPS and test tunnel, complemented by a passive OWASP ZAP scan on the team's own API.",
            ),
            "methodology": ["OWASP ZAP", "Burp Suite", "jwt_tool", "sqlmap", "kiterunner", "CVSS v3.1"],
            "zapComparison": {
                "tool": "OWASP ZAP (Passive)",
                "baseline": {"high": 0, "medium": 1, "low": 2, "info": 3},
                "after": PB_ZAP_AFTER,
                "note": ltext(
                    "Resultado final real extraído de zap/zap_report.json: 0 High, 0 Medium, 0 Low e apenas alertas informativos.",
                    "Actual final result parsed from zap/zap_report.json: 0 High, 0 Medium, 0 Low, and informational alerts only.",
                ),
            },
            "findings": [
                {
                    "id": "ADV-01",
                    "title": ltext("Ausência de Rate Limiting em rotas protegidas", "Missing Rate Limiting on protected routes"),
                    "severity": "medium",
                    "category": "API4:2023 / CVSS 4.3",
                    "status": "documented",
                    "endpoint": "POST /predict/classify",
                    "impact": ltext(
                        "25/25 requisições consecutivas retornaram 201 sem HTTP 429.",
                        "25/25 consecutive requests returned 201 without any HTTP 429.",
                    ),
                    "remediation": ltext(
                        "Registrar SlowAPIMiddleware em main.py e aplicar limites explícitos por rota.",
                        "Register SlowAPIMiddleware in main.py and enforce explicit per-route limits.",
                    ),
                },
                {
                    "id": "ADV-02",
                    "title": ltext("Exposição pública de /docs e /openapi.json", "Public exposure of /docs and /openapi.json"),
                    "severity": "medium",
                    "category": "API8:2023 / CVSS 5.3",
                    "status": "documented",
                    "endpoint": "GET /docs, GET /openapi.json",
                    "impact": ltext(
                        "Expõe mapa completo de endpoints e DTOs sem autenticação.",
                        "Exposes full endpoint and DTO map without authentication.",
                    ),
                    "remediation": ltext(
                        "Definir APP_ENV=production por padrão e desabilitar schema público fora de dev.",
                        "Default APP_ENV=production and disable public schemas outside dev.",
                    ),
                },
                {
                    "id": "ADV-04",
                    "title": ltext("Oráculo de existência 403 vs 404 em /predict/{id}", "403 vs 404 existence oracle on /predict/{id}"),
                    "severity": "medium",
                    "category": "API1:2023 / CVSS 4.3",
                    "status": "documented",
                    "endpoint": "GET /predict/{id}",
                    "impact": ltext(
                        "Diferença de status permite enumerar IDs de terceiros.",
                        "Status code discrepancy allows enumerating third-party IDs.",
                    ),
                    "remediation": ltext(
                        "Retornar HTTP 404 uniforme tanto para IDs inexistentes quanto não autorizados.",
                        "Return uniform HTTP 404 for both nonexistent and unauthorized IDs.",
                    ),
                },
                {
                    "id": "ADV-06",
                    "title": ltext("CORS, CSP e cabeçalhos globais (hardening)", "CORS, CSP & global headers hardening"),
                    "severity": "low",
                    "category": "API8:2023 / CVSS 3.7",
                    "status": "documented",
                    "endpoint": "/* (middleware)",
                    "impact": ltext(
                        "CSP permissiva e cabeçalhos de diagnóstico ampliam superfície desnecessariamente.",
                        "Permissive CSP and diagnostic headers unnecessarily widen attack surface.",
                    ),
                    "remediation": ltext(
                        "Restringir allow_origins, endurecer CSP e remover X-Process-Time em produção.",
                        "Restrict allow_origins, tighten CSP, and remove X-Process-Time in production.",
                    ),
                },
            ],
        },
        "reportSections": [
            {
                "id": "pb-ai-summary",
                "title": ltext("Visão Consolidada (TP1–TP5)", "Consolidated Overview (TP1–TP5)"),
                "summary": ltext(
                    "Projeto colaborativo (Cauã, Guilherme, Gustavo e Marcos) integrando EDA, FastAPI, ML, agente autônomo e auditoria Red/Blue Team.",
                    "Collaborative project (Cauã, Guilherme, Gustavo, and Marcos) integrating EDA, FastAPI, ML, autonomous agent, and Red/Blue Team auditing.",
                ),
                "metrics": [
                    {"label": ltext("EDA Notebook", "EDA Notebook"), "value": "80 cells · 10 plots"},
                    {"label": ltext("Achados Red Team", "Red Team Findings"), "value": "6 (Low–Med)"},
                    {"label": ltext("ZAP Final", "ZAP Final"), "value": "0 High/Med/Low"},
                ],
                "highlights": [
                    ltext("Resistiu a forja de JWT, BOLA direto, BFLA, SQLi e Mass Assignment.", "Withstood JWT forgery, direct BOLA, BFLA, SQLi, and Mass Assignment."),
                    ltext("Documentação completa de DFD e evidências sanitizadas.", "Complete DFD documentation and sanitized findings."),
                ],
            }
        ],
    },
]

for work in WORKS:
    out_file = WORKS_DIR / f"{work['id']}.json"
    out_file.write_text(json.dumps(work, indent=2, ensure_ascii=False) + "\n")

print(f"Generated {len(WORKS)} work entries in {WORKS_DIR}")
