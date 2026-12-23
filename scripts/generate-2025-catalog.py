#!/usr/bin/env python3
"""Generate the 2025.1 (25E1-25E2) catalog JSON files from verified repos, tests, and dates."""

import json
import os
import shutil

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKS_DIR = os.path.join(ROOT_DIR, "src", "content", "works", "2025")

if os.path.exists(WORKS_DIR):
    shutil.rmtree(WORKS_DIR)
os.makedirs(WORKS_DIR, exist_ok=True)


def ltext(pt: str, en: str) -> dict[str, str]:
    return {"pt": pt, "en": en}


WORKS = [
    {
        "id": "2025-25e1-tp-java",
        "year": 2025,
        "term": "25E1",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Fundamentos de Desenvolvimento com Java", "Java Development Foundations"),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2025-03-16",
        "dateSource": "git",
        "repoName": "TP-Java",
        "repoUrl": "https://github.com/Phoenix7290/TP-Java",
        "title": ltext("Laboratórios Práticos Java (TP1 a TP3)", "Java Practical Labs (TP1 to TP3)"),
        "objective": ltext(
            "Consolidar entrada/saída via Scanner, controle de fluxo e modelagem inicial orientada a objetos (produtos, contas bancárias e formas geométricas).",
            "Consolidate console I/O with Scanner, control flow, and foundational object-oriented modeling (products, bank accounts, and geometric shapes).",
        ),
        "learned": ltext(
            "Organização de pacotes Maven por etapa (tp1, tp2, tp3), separação entre classes de domínio e drivers de console, e padronização de construtores e encapsulamento.",
            "Organizing Maven packages per stage (tp1, tp2, tp3), separating domain classes from console drivers, and standardizing constructors and encapsulation.",
        ),
        "stack": ["Java 21", "Maven", "OOP", "CLI"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/tp-java.json",
        "supportsMobileToggle": False,
        "consoleOutput": "$ docker run --rm maven:3.9-eclipse-temurin-21 mvn compile -q\nEXIT_CODE=0 (COMPILE_OK across tp1, tp2, tp3)",
        "exercises": [
            {
                "id": "tp1",
                "label": ltext("TP1 · Ambiente & CLI Inicial", "TP1 · Setup & Initial CLI"),
                "objective": ltext(
                    "Configuração do projeto Maven, entrada interativa com Scanner e primeiros programas de console.",
                    "Maven project setup, interactive Scanner input, and initial console programs.",
                ),
                "tags": ["Java", "Maven", "CLI"],
            },
            {
                "id": "tp2",
                "label": ltext("TP2 · Lógica e Estruturas (Ex01–Ex12)", "TP2 · Logic & Control Flow (Ex01–Ex12)"),
                "objective": ltext(
                    "Série de 12 exercícios cobrindo médias, conversões, validação de entradas, laços e lógica condicional.",
                    "Series of 12 exercises covering averages, conversions, input validation, loops, and conditional logic.",
                ),
                "tags": ["Java", "Control Flow", "Algorithms"],
            },
            {
                "id": "tp3",
                "label": ltext("TP3 · Classes e Construtores (Ex01–Ex12)", "TP3 · Classes & Constructors (Ex01–Ex12)"),
                "objective": ltext(
                    "Modelagem de entidades (BankAccount, Product, Car, Circle, Sphere) com construtores e métodos de instância.",
                    "Entity modeling (BankAccount, Product, Car, Circle, Sphere) with constructors and instance methods.",
                ),
                "tags": ["Java", "OOP", "Encapsulation"],
            },
        ],
    },
    {
        "id": "2025-25e1-tp-c-sharp",
        "year": 2025,
        "term": "25E1",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Fundamentos de Desenvolvimento com C#", "C# Development Foundations"),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2025-03-17",
        "dateSource": "git",
        "repoName": "TP-C-Sharp",
        "repoUrl": "https://github.com/Phoenix7290/TP-C-Sharp",
        "title": ltext("Laboratórios Práticos C# / .NET 8 (TP1 a TP3)", "C# / .NET 8 Practical Labs (TP1 to TP3)"),
        "objective": ltext(
            "Dominar tipagem estática em C#, manipulação de datas (DateTime), fluxo condicional e modelagem de classes, propriedades e construtores.",
            "Master static typing in C#, DateTime parsing/calculations, conditional flow, and class modeling with properties and constructors.",
        ),
        "learned": ltext(
            "Uso de roteador CLI em Program.cs para executar todos os TPs em um único projeto .NET 8, aplicando namespaces separados e propriedades automáticas.",
            "Using a unified CLI router in Program.cs to run all labs inside one .NET 8 project with clean namespaces and auto-implemented properties.",
        ),
        "stack": ["C#", ".NET 8", "OOP", "CLI"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/tp-c-sharp.json",
        "supportsMobileToggle": False,
        "consoleOutput": "$ docker run --rm mcr.microsoft.com/dotnet/sdk:8.0 dotnet build TP-C#.csproj\nBuild succeeded. 6 Warning(s), 0 Error(s)",
        "exercises": [
            {
                "id": "tp1",
                "label": ltext("TP1 · Sintaxe & Console .NET", "TP1 · .NET Syntax & Console"),
                "objective": ltext(
                    "Configuração do ambiente .NET 8, roteamento de menu no Program.cs e exercícios introdutórios.",
                    ".NET 8 setup, menu routing in Program.cs, and introductory console exercises.",
                ),
                "tags": ["C#", ".NET 8", "CLI"],
            },
            {
                "id": "tp2",
                "label": ltext("TP2 · Datas & Validações (Ex01–Ex12)", "TP2 · Dates & Validation (Ex01–Ex12)"),
                "objective": ltext(
                    "Parsing seguro de DateTime, cálculos de idade/intervalos, formatação e validações numéricas em 12 exercícios.",
                    "Safe DateTime parsing, age/interval arithmetic, formatting, and numeric validation across 12 exercises.",
                ),
                "tags": ["C#", "DateTime", "Validation"],
            },
            {
                "id": "tp3",
                "label": ltext("TP3 · Classes e Domínio (Ex01–Ex12)", "TP3 · Classes & Domain (Ex01–Ex12)"),
                "objective": ltext(
                    "Modelagem de Circle, Sphere, Enrollment, Person e Ticket com sobrecarga de construtores e regras de estado.",
                    "Modeling Circle, Sphere, Enrollment, Person, and Ticket with constructor overloads and state rules.",
                ),
                "tags": ["C#", "OOP", "Classes"],
            },
        ],
    },
    {
        "id": "2025-25e1-at-c-sharp",
        "year": 2025,
        "term": "25E1",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Fundamentos de Desenvolvimento com C#", "C# Development Foundations"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-04-01",
        "dateSource": "git",
        "repoName": "AT-C-Sharp",
        "repoUrl": "https://github.com/Phoenix7290/AT-C-Sharp",
        "title": ltext("Assessment C# (.NET 8) — Estruturas, OO e Persistência em Arquivo", "C# (.NET 8) Assessment — Data Structures, OOP & File I/O"),
        "objective": ltext(
            "Resolver 12 desafios práticos progressivos em C#, evoluindo de manipulação de strings e datas até herança (Funcionario/Gerente), formatadores abstratos e persistência de contatos.",
            "Solve 12 progressive C# challenges evolving from string/date processing to inheritance (Funcionario/Gerente), abstract formatters, and file-backed contact persistence.",
        ),
        "learned": ltext(
            "Uso de polimorfismo com classes abstratas (ContactFormatter) no Ex12 e tratamento defensivo de exceções em leitura/gravação de arquivos texto.",
            "Applying polymorphism with abstract classes (ContactFormatter) in Ex12 and defensive exception handling for text file persistence.",
        ),
        "stack": ["C#", ".NET 8", "Inheritance", "File I/O"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/at-c-sharp.json",
        "supportsMobileToggle": False,
        "consoleOutput": "$ docker run --rm mcr.microsoft.com/dotnet/sdk:8.0 dotnet build AT-C-Sharp.csproj\nBuild succeeded. 6 Warning(s), 0 Error(s)",
        "exercises": [
            {"id": "ex01", "label": ltext("Ex01 · Saída Formatada", "Ex01 · Formatted Output"), "objective": ltext("Interpolação de strings e entrada de perfil básico.", "String interpolation and basic profile output."), "tags": ["C#"]},
            {"id": "ex02", "label": ltext("Ex02 · Cifra / Manipulação de Nome", "Ex02 · String Manipulation"), "objective": ltext("Transformação caractere a caractere de entrada textual.", "Character-level transformation of user text input."), "tags": ["Strings"]},
            {"id": "ex03", "label": ltext("Ex03 · Calculadora CLI", "Ex03 · CLI Calculator"), "objective": ltext("Seleção de operação matemática com validação de entrada.", "Math operation selection with input validation."), "tags": ["Control Flow"]},
            {"id": "ex04", "label": ltext("Ex04 · Cálculo de Datas", "Ex04 · Date Arithmetic"), "objective": ltext("Validação de data brasileira (dd/MM/yyyy) e contagem de dias.", "Date validation (dd/MM/yyyy) and day-span computation."), "tags": ["DateTime"]},
            {"id": "ex05", "label": ltext("Ex05 · Contagem Regressiva de Formatura", "Ex05 · Graduation Countdown"), "objective": ltext("Diferença temporal entre data atual e marco futuro.", "Time span calculation between current date and target milestone."), "tags": ["DateTime"]},
            {"id": "ex06", "label": ltext("Ex06 · Classe Aluno", "Ex06 · Student Class"), "objective": ltext("Entidade Aluno com cálculo de média e situação acadêmica.", "Student class encapsulating grade average and pass status."), "tags": ["OOP"]},
            {"id": "ex07", "label": ltext("Ex07 · Conta Bancária", "Ex07 · Bank Account"), "objective": ltext("Encapsulamento de saldo com depósitos e saques validados.", "Saldo encapsulation with validated deposits and withdrawals."), "tags": ["OOP"]},
            {"id": "ex08", "label": ltext("Ex08 · Herança Funcionario/Gerente", "Ex08 · Employee Inheritance"), "objective": ltext("Sobrescrita de cálculo salarial via herança.", "Salary computation override using class inheritance."), "tags": ["Inheritance"]},
            {"id": "ex09", "label": ltext("Ex09 · Controle de Estoque", "Ex09 · Inventory Manager"), "objective": ltext("Registro em memória e persistência de produtos em arquivo.", "In-memory tracking and file persistence of inventory items."), "tags": ["File I/O"]},
            {"id": "ex10", "label": ltext("Ex10 · Jogo de Adivinhação", "Ex10 · Guessing Game"), "objective": ltext("Laço interativo com geração aleatória e contagem de tentativas.", "Interactive loop with RNG and attempt limits."), "tags": ["RNG", "Loops"]},
            {"id": "ex11", "label": ltext("Ex11 · Agenda em Arquivo", "Ex11 · File Contact Book"), "objective": ltext("Menu CRUD de contatos salvo em arquivo texto local.", "Text-file backed contact manager CLI."), "tags": ["File I/O"]},
            {"id": "ex12", "label": ltext("Ex12 · Formatadores Polimórficos", "Ex12 · Polymorphic Formatters"), "objective": ltext("Renderização de contatos em múltiplos formatos com ContactFormatter abstrato.", "Rendering contacts in multiple layouts via abstract ContactFormatter."), "tags": ["Polymorphism"]},
        ],
    },
    {
        "id": "2025-25e1-at-java",
        "year": 2025,
        "term": "25E1",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Fundamentos de Desenvolvimento com Java", "Java Development Foundations"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-04-01",
        "dateSource": "git",
        "repoName": "AT-Java",
        "repoUrl": "https://github.com/Phoenix7290/AT-Java",
        "title": ltext("Assessment Java 21 — OO, Herança, Arrays e Persistência", "Java 21 Assessment — OOP, Inheritance, Arrays & File Persistence"),
        "objective": ltext(
            "Implementar 12 programas modulares em Java 21 aplicando encapsulamento, hierarquia de funcionários (Funcionario/Gerente/Estagiario), arrays e registro de compras em arquivo.",
            "Implement 12 modular Java 21 programs applying encapsulation, employee hierarchy (Funcionario/Gerente/Estagiario), arrays, and file-backed purchase logs.",
        ),
        "learned": ltext(
            "Estruturação limpa em pacotes por exercício com classes de domínio isoladas (Veiculo, Aluno, ContaBancaria, Funcionario) compilando sem warnings sob JDK 21.",
            "Clean per-exercise package layout isolating domain entities (Veiculo, Aluno, ContaBancaria, Funcionario) compiling cleanly on JDK 21.",
        ),
        "stack": ["Java 21", "Maven", "OOP", "File I/O"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/at-java.json",
        "supportsMobileToggle": False,
        "consoleOutput": "$ docker run --rm maven:3.9-eclipse-temurin-21 mvn compile -q\nEXIT_CODE=0 (COMPILE_OK across AT Exercise01..Exercise12)",
        "exercises": [
            {"id": "ex01", "label": ltext("Ex01 · Perfil & Ambiente", "Ex01 · Setup & Profile"), "objective": ltext("Validação da toolchain Java 21 e saída de perfil.", "Java 21 toolchain verification and console output."), "tags": ["Java"]},
            {"id": "ex02", "label": ltext("Ex02 · Validador de Senha", "Ex02 · Password Validator"), "objective": ltext("Checagem de critérios de complexidade via laço interativo.", "Complexity rule validation inside interactive retry loop."), "tags": ["Validation"]},
            {"id": "ex03", "label": ltext("Ex03 · Calculadora de Imposto", "Ex03 · Tax Calculator"), "objective": ltext("Faixas progressivas aplicadas a rendimento informado.", "Progressive tax brackets computed from salary input."), "tags": ["Logic"]},
            {"id": "ex04", "label": ltext("Ex04 · Simulador de Empréstimo", "Ex04 · Loan Simulator"), "objective": ltext("Cálculo de parcelas e juros sobre valor financiado.", "Installment and interest calculations."), "tags": ["Math"]},
            {"id": "ex05", "label": ltext("Ex05 · Simulação CGI/HTTP", "Ex05 · CGI/HTTP Output"), "objective": ltext("Emissão formatada de cabeçalhos e corpo HTML simulado.", "Formatted response headers and HTML body emission."), "tags": ["HTTP"]},
            {"id": "ex06", "label": ltext("Ex06 · Classe Veiculo", "Ex06 · Vehicle Class"), "objective": ltext("Modelagem de veículo com atualização de quilometragem.", "Vehicle domain class with mileage update methods."), "tags": ["OOP"]},
            {"id": "ex07", "label": ltext("Ex07 · Classe Aluno", "Ex07 · Student Class"), "objective": ltext("Armazenamento de notas e verificação de aprovação.", "Grade aggregation and approval verification."), "tags": ["OOP"]},
            {"id": "ex08", "label": ltext("Ex08 · Hierarquia Funcionario", "Ex08 · Employee Hierarchy"), "objective": ltext("Base Funcionario especializada em Gerente e Estagiario.", "Base Funcionario specialized into Gerente and Estagiario."), "tags": ["Inheritance"]},
            {"id": "ex09", "label": ltext("Ex09 · ContaBancaria", "Ex09 · Bank Account"), "objective": ltext("Operações seguras de depósito, saque e extrato.", "Safe deposit, withdrawal, and balance statement operations."), "tags": ["Encapsulation"]},
            {"id": "ex10", "label": ltext("Ex10 · Registro de Compras", "Ex10 · Purchase Logger"), "objective": ltext("Leitura de compras e persistência/leitura em arquivo texto.", "Storing and reading structured purchases in text files."), "tags": ["File I/O"]},
            {"id": "ex11", "label": ltext("Ex11 · Simulador de Loteria", "Ex11 · Lottery Checker"), "objective": ltext("Geração de 6 dezenas e comparação contra aposta do usuário.", "Drawing 6 random numbers and matching user guesses."), "tags": ["Arrays", "RNG"]},
            {"id": "ex12", "label": ltext("Ex12 · Chat de Console", "Ex12 · Console Chat"), "objective": ltext("Alternância de mensagens em array entre dois usuários.", "Turn-based array message exchange between two users."), "tags": ["Arrays", "CLI"]},
        ],
    },
    {
        "id": "2025-25e2-pb-camisa-plus",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Projeto de Bloco: Desenvolvimento Back-End", "Capstone Block: Back-End Engineering"),
        "discipline": ltext("Projeto de Bloco — Sistema PDV Camisa+", "Capstone Project — Camisa+ POS System"),
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2025-05-12",
        "dateSource": "git",
        "repoName": "Projeto-Backend",
        "repoUrl": "https://github.com/Phoenix7290/Projeto-Backend",
        "title": ltext("Camisa+ PDV — Arquitetura em Camadas, Regras de Estoque e Testes JUnit 5", "Camisa+ POS — Layered Architecture, Inventory Rules & JUnit 5 Tests"),
        "objective": ltext(
            "Projetar e implementar o núcleo back-end de um sistema de Ponto de Venda (PDV) para gestão de camisetas, marcas, categorias, transações e alertas de estoque mínimo (< 10 unidades).",
            "Design and implement the back-end core of a Point-of-Sale (POS) system managing apparel products, brands, categories, transactions, and low-stock alerts (< 10 units).",
        ),
        "learned": ltext(
            "Separação entre domain/, service/, repository/ e modelos JSON com Jackson; uso de Mocks em BrandServiceTest, CategoryServiceTest, ProductServiceTest e TransactionServiceTest (37/37 testes de serviço aprovados). Pontos de melhoria mapeados: corrigir caminhos relativos em InFile*RepositoryTest para rodar em CI independente de diretório de trabalho.",
            "Layer isolation across domain/, service/, repository/, and Jackson JSON models; isolating business rules in BrandServiceTest, CategoryServiceTest, ProductServiceTest, and TransactionServiceTest (37/37 service tests passing). Mapped improvement: make InFile*RepositoryTest paths CWD-independent for CI.",
        ),
        "stack": ["Java 21", "Maven", "JUnit 5", "Mockito", "Jackson JSON"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/projeto-backend.json",
        "supportsMobileToggle": False,
        "testSummary": {
            "runner": "Maven Surefire + JUnit 5 + Mockito (docker maven:3.9-eclipse-temurin-21)",
            "total": 65,
            "passed": 53,
            "failed": 0,
            "errors": 12,
            "skipped": 0,
            "note": ltext(
                "37/37 testes unitários da camada de serviço aprovados (Brand 8/8, Category 8/8, Product 13/13, Transaction 8/8). Os 12 erros ocorreram exclusivamente nos testes de repositório em arquivo (InFile*RepositoryTest).",
                "37/37 unit tests in the service layer passed (Brand 8/8, Category 8/8, Product 13/13, Transaction 8/8). All 12 errors occurred in file-backed repository tests (InFile*RepositoryTest).",
            ),
        },
        "endpoints": [
            {
                "method": "POST",
                "path": "/pdv/products",
                "statusCode": 201,
                "description": ltext(
                    "Simulação do caso de uso ProductService.create com Brand/Category validados.",
                    "Simulation of ProductService.create use case with validated Brand/Category.",
                ),
                "samplePayload": '{\n  "name": "Camisa Seleção Retro",\n  "price": 189.90,\n  "stock": 14,\n  "brandId": "br-01",\n  "categoryId": "cat-retro"\n}',
                "sampleResponse": '{\n  "id": "prod-7b2f",\n  "name": "Camisa Seleção Retro",\n  "price": 189.9,\n  "stock": 14,\n  "lowStockAlert": false\n}',
            },
            {
                "method": "POST",
                "path": "/pdv/transactions",
                "statusCode": 201,
                "description": ltext(
                    "Registro de venda em TransactionService com baixa automática de estoque e disparo de alerta abaixo de 10 unidades.",
                    "TransactionService sale flow deducting inventory and flagging low-stock alert below 10 units.",
                ),
                "samplePayload": '{\n  "paymentMethod": "PIX",\n  "items": [{ "productId": "prod-7b2f", "quantity": 6 }]\n}',
                "sampleResponse": '{\n  "transactionId": "tx-91c0",\n  "status": "COMPLETED",\n  "total": 1139.4,\n  "updatedStock": 8,\n  "alert": "LOW_STOCK_THRESHOLD_BELOW_10"\n}',
            },
        ],
        "consoleOutput": "$ mvn test -B\nBrandServiceTest: Tests run: 8, Failures: 0, Errors: 0\nCategoryServiceTest: Tests run: 8, Failures: 0, Errors: 0\nProductServiceTest: Tests run: 13, Failures: 0, Errors: 0\nTransactionServiceTest: Tests run: 8, Failures: 0, Errors: 0\nInFile*RepositoryTest: 28 tests, 16 passed, 12 Errors\nTotal: Tests run: 65, Failures: 0, Errors: 12, Skipped: 0",
        "exercises": [
            {"id": "overview", "label": ltext("TP1–TP5 + AT · Núcleo PDV", "TP1–TP5 + AT · POS Core"), "objective": ltext("Evolução incremental registrada nos relatórios TP1–TP5 e AT: definição de papéis Admin/Vendedor, entidades de domínio, serviços testados com Mockito, persistência JSON e baixa automática de estoque no PDV.", "Incremental progression documented across TP1–TP5 and AT reports: Admin/Seller roles, domain entities, Mockito-tested services, JSON file persistence, and automated POS stock deduction."), "tags": ["Architecture", "DDD", "JUnit 5"]},
        ],
    },
    {
        "id": "2025-25e2-ext-teste-fj",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Extensão Universitária", "University Extension"),
        "discipline": ltext("Projeto de Extensão — FJ Academia", "Extension Project — FJ Gym"),
        "kind": "case-study",
        "assessmentType": "EXT",
        "date": "2025-05-24",
        "dateSource": "git",
        "repoName": "Teste-FJ",
        "repoUrl": "https://github.com/Phoenix7290/Teste-FJ",
        "title": ltext("FJ Academia — Portal Institucional e Perfis de Personais", "FJ Gym — Institutional Portal & Trainer Profiles"),
        "objective": ltext(
            "Desenvolver aplicação React + TypeScript + Tailwind para divulgação da academia e consulta detalhada de instrutores via rotas dinâmicas.",
            "Build a React + TypeScript + Tailwind application showcasing the gym and trainer profiles with dynamic detail routes.",
        ),
        "learned": ltext(
            "Prototipagem prévia no Figma em sprints Scrum e publicação estática em subpath isolado convertendo createBrowserRouter para createHashRouter no viewer.",
            "Scrum sprint delivery backed by Figma wireframes, and adapting createBrowserRouter to createHashRouter for isolated subpath hosting.",
        ),
        "stack": ["React 18", "TypeScript", "Tailwind CSS", "React Router", "Vite"],
        "demoStatus": "live-browser",
        "demoEntryUrl": "/demos/2025/teste-fj/index.html",
        "codeIndexUrl": "/code-index/2025/teste-fj.json",
        "supportsMobileToggle": True,
        "exercises": [],
    },
    {
        "id": "2025-25e2-ext-taskflow",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Projetos Interdisciplinares", "Interdisciplinary Projects"),
        "discipline": ltext("Desenvolvimento Web Full-Stack (Python/Django)", "Full-Stack Web Development (Python/Django)"),
        "kind": "case-study",
        "assessmentType": "EXT",
        "date": "2025-06-01",
        "dateSource": "git",
        "repoName": "TaskFlow",
        "repoUrl": "https://github.com/Phoenix7290/TaskFlow",
        "title": ltext("TaskFlow — Gerenciador de Projetos e Tarefas em Django + PostgreSQL", "TaskFlow — Project & Task Manager with Django + PostgreSQL"),
        "objective": ltext(
            "Colaboração em equipe para gerenciar projetos, tarefas, filtros, contas de usuário e templates responsivos usando Django, PostgreSQL e Bootstrap.",
            "Team project managing projects, tasks, filters, user accounts, and responsive views using Django, PostgreSQL, and Bootstrap.",
        ),
        "learned": ltext(
            "Integração de Class-Based Views (TaskListView, ProjectCreateView) com templates front-end em equipe; auditoria de segurança identificou settings.py com credenciais de desenvolvimento — mantido fora do índice público.",
            "Collaborating on Class-Based Views (TaskListView, ProjectCreateView) and front-end templates; archive sanitization excluded dev credentials in settings.py from public code indexes.",
        ),
        "stack": ["Python", "Django", "PostgreSQL", "Bootstrap"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/taskflow.json",
        "supportsMobileToggle": False,
        "endpoints": [
            {
                "method": "GET",
                "path": "/tasks/",
                "statusCode": 200,
                "description": ltext("TaskListView — listagem paginada/filtrada de tarefas do usuário.", "TaskListView — user task listing and filter view."),
                "sampleResponse": '{\n  "view": "TaskListView",\n  "template": "task/task_list.html",\n  "authRequired": true\n}',
            },
            {
                "method": "POST",
                "path": "/tasks/create/",
                "statusCode": 302,
                "description": ltext("TaskCreateView — criação de tarefa associada a um Project.", "TaskCreateView — creates a Task linked to a Project."),
                "samplePayload": '{\n  "title": "Revisar migrations",\n  "project_id": 2,\n  "status": "pending"\n}',
                "sampleResponse": '{\n  "redirect": "/tasks/",\n  "created": true\n}',
            },
            {
                "method": "GET",
                "path": "/projects/<id>/",
                "statusCode": 200,
                "description": ltext("ProjectDetailView — detalhes do projeto e tarefas vinculadas.", "ProjectDetailView — project details and linked tasks."),
                "sampleResponse": '{\n  "view": "ProjectDetailView",\n  "project": { "id": 2, "tasksCount": 5 }\n}',
            },
        ],
        "exercises": [],
    },
    {
        "id": "2025-25e2-tp-webjava",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Testes Automatizados e Web Services em Java", "Automated Testing & Java Web Services"),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2025-06-04",
        "dateSource": "git",
        "repoName": "TP-WebJava",
        "repoUrl": "https://github.com/Phoenix7290/TP-WebJava",
        "title": ltext("Testes com Dublês (Stub/Fake/Spy/Mock) e Cliente HTTP Java (TP1–TP3)", "Test Doubles (Stub/Fake/Spy/Mock) & Java HTTP Client (TP1–TP3)"),
        "objective": ltext(
            "Aplicar TDD, JUnit 5, dublês de teste manuais e Mockito no cálculo de reembolsos médicos, além de cliente HTTP Java com HttpURLConnection no TP3.",
            "Apply TDD, JUnit 5, manual test doubles and Mockito in a medical reimbursement calculator, plus a Java HttpURLConnection API client in TP3.",
        ),
        "learned": ltext(
            "Diferença prática entre Stub (PlanoSaudeStub), Fake (HistoricoConsultasFake), Spy (AuditoriaSpy) e Mocks. A execução no JDK 21 validou 31/40 testes, revelando incompatibilidade de bytecode do Mockito antigo no NovaCalculadoraReembolsoTest e dependência externa de rede no TP3.",
            "Practical distinction between Stub (PlanoSaudeStub), Fake (HistoricoConsultasFake), Spy (AuditoriaSpy), and Mocks. JDK 21 execution verified 31/40 tests, exposing legacy Mockito bytecode incompatibility in NovaCalculadoraReembolsoTest and external API dependency in TP3.",
        ),
        "stack": ["Java 21", "JUnit 5", "Mockito", "HttpURLConnection", "Maven"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/tp-webjava.json",
        "supportsMobileToggle": False,
        "testSummary": {
            "runner": "Maven Surefire + JUnit 5 (docker maven:3.9-eclipse-temurin-21)",
            "total": 40,
            "passed": 31,
            "failed": 4,
            "errors": 5,
            "skipped": 0,
            "note": ltext(
                "CalculadoraReembolsoTest (13/13), HistoricoConsultasTest (2/2), ScientificCalculatorTest (15/16), NovaCalculadoraReembolsoTest (1/6 — erro de instrumentação Mockito/JDK21), EntitiesApiClientTest (0/3 — API externa offline).",
                "CalculadoraReembolsoTest (13/13), HistoricoConsultasTest (2/2), ScientificCalculatorTest (15/16), NovaCalculadoraReembolsoTest (1/6 — Mockito/JDK21 instrumentation error), EntitiesApiClientTest (0/3 — external API offline).",
            ),
        },
        "consoleOutput": "$ mvn test -B\nScientificCalculatorTest: 16 run, 1 Failure\nCalculadoraReembolsoTest: 13 run, 0 Failures (PASS)\nHistoricoConsultasTest: 2 run, 0 Failures (PASS)\nNovaCalculadoraReembolsoTest: 6 run, 5 Errors (Mockito on JDK 21)\nEntitiesApiClientTest: 3 run, 3 Failures (external HTTP dependency)\nTotal: Tests run: 40, Failures: 4, Errors: 5, Skipped: 0",
        "exercises": [
            {"id": "tp1", "label": ltext("TP1 · ScientificCalculator & JUnit 5", "TP1 · ScientificCalculator & JUnit 5"), "objective": ltext("Cobertura de testes unitários e asserções de exceção para calculadora científica.", "Unit test coverage and exception assertions for a scientific calculator."), "tags": ["JUnit 5", "TDD"]},
            {"id": "tp2", "label": ltext("TP2 · Reembolso (Stub/Fake/Spy/Mock)", "TP2 · Reimbursement Doubles"), "objective": ltext("Isolamento de dependências de plano de saúde, auditoria e histórico via interfaces e dublês.", "Isolating insurance plan, audit, and history dependencies with test doubles."), "tags": ["Stub", "Fake", "Spy", "Mockito"]},
            {"id": "tp3", "label": ltext("TP3 · EntitiesApiClient (REST Client)", "TP3 · EntitiesApiClient (REST Client)"), "objective": ltext("Requisições GET/POST/DELETE em Java puro contra endpoint REST de entidades.", "Pure-Java GET/POST/DELETE requests against a REST entities endpoint."), "tags": ["HTTP", "REST Client"]},
        ],
    },
    {
        "id": "2025-25e2-tp-c-sharp-razor",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Desenvolvimento Web com .NET e Bases de Dados", "Web Development with .NET & Databases"),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2025-06-05",
        "dateSource": "git",
        "repoName": "TP-C-Sharp_Razor",
        "repoUrl": "https://github.com/Phoenix7290/TP-C-Sharp_Razor",
        "title": ltext("Delegates, Razor Pages e EF Core + SQLite (TP1 a TP3)", "Delegates, Razor Pages & EF Core + SQLite (TP1 to TP3)"),
        "objective": ltext(
            "Evoluir de delegates/Func/Action em console C# (TP1) para ASP.NET Core Razor Pages com Data Annotations e EF Core + Fluent API + SQLite Migrations (CityBreaks no TP3).",
            "Progress from C# delegates/Func/Action in console apps (TP1) to ASP.NET Core Razor Pages with Data Annotations and EF Core + Fluent API + SQLite Migrations (CityBreaks in TP3).",
        ),
        "learned": ltext(
            "Modelagem relacional Country -> City -> Property usando Fluent API, Soft Delete com DeletedAt e filtros dinâmicos em Razor Pages sem expor entidades cruas nos formulários.",
            "Relational modeling of Country -> City -> Property with Fluent API, Soft Delete via DeletedAt, and dynamic filtering in Razor Pages with clean PageModels.",
        ),
        "stack": ["C#", ".NET 8", "ASP.NET Razor Pages", "EF Core", "SQLite"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/tp-c-sharp-razor.json",
        "supportsMobileToggle": False,
        "consoleOutput": "$ docker run --rm mcr.microsoft.com/dotnet/sdk:8.0 dotnet build\nTP1-Console, TP1-Razor, TP2-Razor, TP3-Razor: 0 Error(s), 78 Warning(s)",
        "exercises": [
            {"id": "tp1", "label": ltext("TP1 · Delegates, Events & Razor Intro", "TP1 · Delegates, Events & Razor Intro"), "objective": ltext("Delegates customizados, Func/Action/Predicate e primeiras páginas Razor com modelo Event.", "Custom delegates, Func/Action/Predicate, and initial Razor Pages with Event binding."), "tags": ["Delegates", "Razor Pages"]},
            {"id": "tp2", "label": ltext("TP2 · Form Binding & Países", "TP2 · Form Binding & Countries"), "objective": ltext("Validação de formulários com PageModels e lista tipada de Country.", "Form validation with PageModels and typed Country models."), "tags": ["Razor Pages", "Validation"]},
            {"id": "tp3", "label": ltext("TP3 · CityBreaks EF Core + SQLite", "TP3 · CityBreaks EF Core + SQLite"), "objective": ltext("CityBreaksContext, Fluent API configurations, 6 migrations SQLite e CRUD com filtro.", "CityBreaksContext, Fluent API configurations, 6 SQLite migrations, and filtered CRUD."), "tags": ["EF Core", "SQLite", "Fluent API"]},
        ],
    },
    {
        "id": "2025-25e2-at-todo-api",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Testes Automatizados e Web Services em Java", "Automated Testing & Java Web Services"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-06-17",
        "dateSource": "git",
        "repoName": "ToDo-API",
        "repoUrl": "https://github.com/Phoenix7290/ToDo-API",
        "title": ltext("ToDo-API — API REST em Javalin + JPA/Hibernate + H2 e JUnit 5", "ToDo-API — REST API in Javalin + JPA/Hibernate + H2 & JUnit 5"),
        "objective": ltext(
            "Construir e testar uma API REST leve em Java 21 com framework Javalin, persistência JPA/Hibernate em banco em memória H2 e empacotamento Docker multi-stage.",
            "Build and test a lightweight REST API in Java 21 with Javalin, JPA/Hibernate persistence over H2 in-memory DB, and multi-stage Docker packaging.",
        ),
        "learned": ltext(
            "Desenvolvimento orientado a endpoints com validação de JSON (HTTP 400/404) e suíte 100% aprovada (8/8 em TaskControllerTest). O uso de H2 em memória acelera testes efêmeros, exigindo PostgreSQL ou SQLite em disco ao subir para produção no Raspberry Pi 5.",
            "Endpoint design with explicit HTTP 400/404 error payloads and an 8/8 passing TaskControllerTest suite. In-memory H2 speeds ephemeral tests, whereas production deployment on Raspberry Pi 5 requires disk-backed PostgreSQL or SQLite.",
        ),
        "stack": ["Java 21", "Javalin", "JPA / Hibernate", "H2 DB", "Gradle", "JUnit 5", "Docker"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/todo-api.json",
        "supportsMobileToggle": False,
        "testSummary": {
            "runner": "Gradle 8.5 + JUnit 5 (docker eclipse-temurin:21-jdk)",
            "total": 8,
            "passed": 8,
            "failed": 0,
            "errors": 0,
            "skipped": 0,
            "note": ltext(
                "TaskControllerTest validou todos os endpoints REST e tratamento de JSON inválido.",
                "TaskControllerTest verified every REST route including invalid JSON handling.",
            ),
        },
        "endpoints": [
            {
                "method": "GET",
                "path": "/",
                "statusCode": 200,
                "description": ltext("Autodescoberta de rotas retornando catálogo de endpoints.", "Route discovery endpoint returning JSON catalog."),
                "sampleResponse": '{\n  "message": "Todos os endpoints disponíveis.",\n  "endpoints": [\n    { "method": "GET", "path": "/hello" },\n    { "method": "GET", "path": "/status" },\n    { "method": "POST", "path": "/echo" },\n    { "method": "POST", "path": "/tarefas" },\n    { "method": "GET", "path": "/tarefas" }\n  ]\n}',
            },
            {
                "method": "GET",
                "path": "/status",
                "statusCode": 200,
                "description": ltext("Healthcheck da API com status e timestamp ISO-8601.", "API healthcheck returning ok status and ISO-8601 timestamp."),
                "sampleResponse": '{\n  "status": "ok",\n  "timestamp": "2025-06-17T21:14:00Z"\n}',
            },
            {
                "method": "POST",
                "path": "/echo",
                "statusCode": 200,
                "description": ltext("Retorna exatamente o objeto EchoRequest enviado no corpo JSON.", "Echoes back the validated JSON EchoRequest payload."),
                "samplePayload": '{\n  "mensagem": "teste"\n}',
                "sampleResponse": '{\n  "mensagem": "teste"\n}',
            },
            {
                "method": "GET",
                "path": "/saudacao/Ryan",
                "statusCode": 200,
                "description": ltext("Parâmetro de rota {nome} retornando saudação JSON UTF-8.", "Path parameter {nome} returning UTF-8 JSON greeting."),
                "sampleResponse": '{\n  "mensagem": "Olá, Ryan!"\n}',
            },
            {
                "method": "POST",
                "path": "/tarefas",
                "statusCode": 201,
                "description": ltext("Persiste nova Task no EntityManager H2 gerando UUID e dataCriacao.", "Persists a new Task via JPA EntityManager generating UUID and timestamp."),
                "samplePayload": '{\n  "titulo": "Estudar Javalin",\n  "descricao": "Validar testes JUnit 5",\n  "concluida": false\n}',
                "sampleResponse": '{\n  "id": "550e8400-e29b-41d4-a716-446655440000",\n  "titulo": "Estudar Javalin",\n  "descricao": "Validar testes JUnit 5",\n  "concluida": false,\n  "dataCriacao": "2025-06-17T21:15:10Z"\n}',
            },
            {
                "method": "GET",
                "path": "/tarefas",
                "statusCode": 200,
                "description": ltext("Consulta JPA SELECT t FROM Task t retornando todas as tarefas.", "JPA query returning all persisted tasks."),
                "sampleResponse": '[\n  {\n    "id": "550e8400-e29b-41d4-a716-446655440000",\n    "titulo": "Estudar Javalin",\n    "concluida": false\n  }\n]',
            },
        ],
        "consoleOutput": "$ docker run --rm eclipse-temurin:21-jdk ./gradlew test\n> Task :test (TaskControllerTest: 8 tests passed)\nBUILD SUCCESSFUL in 32s",
        "exercises": [],
    },
    {
        "id": "2025-25e2-at-turismanager",
        "year": 2025,
        "term": "25E2",
        "block": ltext("Bloco Back-End: Java e .NET", "Back-End Track: Java & .NET"),
        "discipline": ltext("Desenvolvimento Web com .NET e Bases de Dados", "Web Development with .NET & Databases"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-06-25",
        "dateSource": "git",
        "repoName": "TurisManager",
        "repoUrl": "https://github.com/Phoenix7290/TurisManager",
        "title": ltext("TurisManager — Portal de Turismo ASP.NET Core Razor Pages + EF Core", "TurisManager — Travel Agency Portal in ASP.NET Core Razor Pages + EF Core"),
        "objective": ltext(
            "Desenvolver aplicação web completa de gestão turística com clientes, países/cidades de destino, pacotes turísticos, reservas, notas e autenticação por Cookie Auth.",
            "Develop a full web travel management application covering customers, destination countries/cities, tour packages, bookings, notes, and Cookie Authentication.",
        ),
        "learned": ltext(
            "Uso de Entity Framework Core Migrations com chaves estrangeiras e partial views Razor (_PacotesPartial). Nota de infraestrutura: o projeto original utiliza SqlServer, que não possui imagem oficial ARM64 para Raspberry Pi 5 — na fase de deploy ao vivo receberá um profile de demo SQLite preservando o domínio e as validações.",
            "Building EF Core Migrations with foreign keys and Razor partial views (_PacotesPartial). Infrastructure note: the original repo targets SqlServer (unsupported natively on ARM64 Raspberry Pi 5), so live deployment will add an isolated SQLite demo profile preserving all domain rules.",
        ),
        "stack": ["C#", ".NET 8", "ASP.NET Razor Pages", "EF Core", "SQL Server / SQLite Profile", "Docker"],
        "demoStatus": "planned-api-proxy",
        "codeIndexUrl": "/code-index/2025/turismanager.json",
        "supportsMobileToggle": False,
        "endpoints": [
            {
                "method": "GET",
                "path": "/PacotesTuristicos",
                "statusCode": 200,
                "description": ltext("Página Razor listando pacotes com carregamento assíncrono parcial (_PacotesPartial).", "Razor Page listing tour packages with partial view rendering (_PacotesPartial)."),
                "sampleResponse": '{\n  "page": "PacotesTuristicos/Index",\n  "auth": "CookieAuthenticationDefaults",\n  "dbNote": "Planned ARM64 SQLite demo profile for Raspberry Pi 5"\n}',
            },
            {
                "method": "POST",
                "path": "/Reservas/CriarReserva",
                "statusCode": 302,
                "description": ltext("Cria reserva vinculando Cliente e PacoteTuristico com validação de capacidade.", "Creates booking linking Cliente and PacoteTuristico with capacity validation."),
                "samplePayload": '{\n  "clienteId": 1,\n  "pacoteTuristicoId": 3,\n  "dataReserva": "2025-07-10"\n}',
                "sampleResponse": '{\n  "redirect": "/Reservas/Index",\n  "persisted": true\n}',
            },
        ],
        "consoleOutput": "$ docker run --rm mcr.microsoft.com/dotnet/sdk:8.0 dotnet build TurisManager.csproj\nBuild succeeded. 44 Warning(s), 0 Error(s)\n[Infra note] ARM64 Pi5 demo will run with SQLite provider instead of MSSQL.",
        "exercises": [],
    },
    # ==================== 25E3 (Jul - Sep 2025) ====================
    {
        "id": "2025-25e3-tp-python",
        "year": 2025,
        "term": "25E3",
        "block": ltext("Bloco Dados: Python, SQL e Modelagem", "Data Track: Python, SQL & Modeling"),
        "discipline": ltext("Programação com Python", "Python Programming"),
        "kind": "playground",
        "assessmentType": "TP",
        "date": "2025-09-20",
        "dateSource": "git",
        "repoName": "TP-Python",
        "repoUrl": "https://github.com/Phoenix7290/TP-Python",
        "title": ltext("Fundamentos de Python — Estruturas, Strings e Funções (TP1 a TP3)", "Python Foundations — Control Flow, Slicing & Functions (TP1 to TP3)"),
        "objective": ltext(
            "Desenvolver scripts Python modulares cobrindo condicionais e fatiamento de códigos industriais até funções com parâmetros padrão e criptografia simples de pedidos.",
            "Develop modular Python scripts covering conditionals, industrial code string slicing, default-parameter functions, and basic order ciphering.",
        ),
        "learned": ltext(
            "Automatização da árvore de diretórios via create_structure.py e execução em lote por runner (run_all.py); todos os 27 arquivos Python compilam sem erros.",
            "Directory scaffolding via create_structure.py and batch execution with run_all.py; all 27 Python modules compile cleanly.",
        ),
        "stack": ["Python 3", "CLI", "Algorithms", "String Slicing"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/tp-python.json",
        "supportsMobileToggle": False,
        "consoleOutput": "$ python3 tp3/ex02/main.py && python3 tp3/ex03/main.py && python3 tp3/ex12/main.py\n2023\nRN456\n01\n['código', 'limpo', 'melhora', 'manutenção']\ncódigo-limpo-melhora-manutenção\n['A1B2C3', '9X', '99Z']",
        "exercises": [
            {"id": "tp1", "label": ltext("TP1 · Lógica & CLI (Ex01–Ex12)", "TP1 · Logic & CLI (Ex01–Ex12)"), "objective": ltext("12 exercícios introdutórios de variáveis, operações numéricas e condicionais.", "12 introductory exercises on variables, arithmetic, and conditionals."), "tags": ["Python", "CLI"]},
            {"id": "tp2", "label": ltext("TP2 · Regras Financeiras & Laços", "TP2 · Financial Rules & Loops"), "objective": ltext("Classificação de transações, limiares de risco e controle de fluxo com listas e loops.", "Transaction classification, risk thresholds, and loop control flow."), "tags": ["Python", "Control Flow"]},
            {"id": "tp3", "label": ltext("TP3 · Slicing, Funções & Cifras (Ex01–Ex12)", "TP3 · Slicing, Functions & Ciphers (Ex01–Ex12)"), "objective": ltext("Manipulação de identificadores (MON2023-RN456-P01), argumentos nomeados, cifra de pedido e extração por while.", "ID string slicing, named parameters, cipher functions, and pattern extraction."), "tags": ["Python", "Strings", "Functions"]},
        ],
    },
    {
        "id": "2025-25e3-at-sql-livraria",
        "year": 2025,
        "term": "25E3",
        "block": ltext("Bloco Dados: Python, SQL e Modelagem", "Data Track: Python, SQL & Modeling"),
        "discipline": ltext("Visualização de Dados e Introdução a SQL", "Data Visualization & Intro to SQL"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-09-29",
        "dateSource": "pdf",
        "repoName": "Infnet-Library",
        "repoUrl": "https://github.com/Phoenix7290/Infnet-Library",
        "title": ltext("SQL & Looker Studio — Banco da Livraria e Análise de Pedidos Diários", "SQL & Looker Studio — Bookstore Schema & Daily Delivery Analytics"),
        "objective": ltext(
            "Modelar o esquema relacional de uma livraria (livro, cliente, pedido, item_pedido) e construir consultas analíticas SQL sobre prazos de entrega e faturamento (DR1 TP1–TP3 e AT).",
            "Design a bookstore relational schema (livro, cliente, pedido, item_pedido) and write analytical SQL queries on delivery times and revenue (DR1 TP1–TP3 and AT).",
        ),
        "learned": ltext(
            "Preservação histórica de preço unitário em item_pedido (snapshot imutável no ato da compra) e uso de GROUP BY, BETWEEN e AVG() para métricas operacionais. Os dashboards Looker Studio exportados dependiam de fonte nuvem e ficam registrados conceitualmente enquanto o SQL roda ao vivo em SQLite WASM.",
            "Preserving historical unit prices inside item_pedido as purchase-time snapshots and writing GROUP BY, BETWEEN, and AVG() queries. Exported Looker Studio PDFs relied on cloud connectors, so live SQL runs locally via SQLite WASM.",
        ),
        "stack": ["SQL", "PostgreSQL / SQLite WASM", "DBML", "Looker Studio", "Data Modeling"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/sql-modeling.json",
        "supportsMobileToggle": False,
        "sqlSandbox": {
            "schemaName": "livraria_dr1.sqlite (DR1 TP3 + AT)",
            "setupSql": """
CREATE TABLE livro (
  id_livro INTEGER PRIMARY KEY,
  titulo TEXT NOT NULL,
  autor TEXT NOT NULL,
  preco REAL NOT NULL
);
CREATE TABLE cliente (
  id_cliente INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL
);
CREATE TABLE pedido (
  id_pedido INTEGER PRIMARY KEY,
  data_pedido TEXT NOT NULL,
  valor_total REAL NOT NULL,
  id_cliente INTEGER REFERENCES cliente(id_cliente)
);
CREATE TABLE item_pedido (
  id_pedido INTEGER REFERENCES pedido(id_pedido),
  id_livro INTEGER REFERENCES livro(id_livro),
  quantidade INTEGER NOT NULL,
  preco_unitario REAL NOT NULL,
  PRIMARY KEY (id_pedido, id_livro)
);
CREATE TABLE pedidos_diarios (
  id_pedido INTEGER PRIMARY KEY,
  data_pedido TEXT NOT NULL,
  status TEXT NOT NULL,
  tempo_entrega REAL NOT NULL
);

INSERT INTO livro VALUES
  (1, 'Clean Code', 'Robert C. Martin', 120.00),
  (2, 'Designing Data-Intensive Applications', 'Martin Kleppmann', 195.00),
  (3, 'SQL Performance Explained', 'Markus Winand', 110.00),
  (4, 'Domain-Driven Design', 'Eric Evans', 165.00);

INSERT INTO cliente VALUES
  (1, 'Ana Souza', 'ana@example.com'),
  (2, 'Bruno Lima', 'bruno@example.com'),
  (3, 'Carla Mendes', 'carla@example.com');

INSERT INTO pedido VALUES
  (101, '2025-09-01', 230.00, 1),
  (102, '2025-09-03', 195.00, 2),
  (103, '2025-09-06', 275.00, 1),
  (104, '2025-09-12', 110.00, 3);

INSERT INTO item_pedido VALUES
  (101, 1, 1, 120.00),
  (101, 3, 1, 110.00),
  (102, 2, 1, 195.00),
  (103, 4, 1, 165.00),
  (103, 3, 1, 110.00),
  (104, 3, 1, 110.00);

INSERT INTO pedidos_diarios VALUES
  (1, '2025-09-01', 'Entregue', 3.2),
  (2, '2025-09-02', 'Entregue', 1.8),
  (3, '2025-09-03', 'Em Trânsito', 6.4),
  (4, '2025-09-05', 'Cancelado', 0.5),
  (5, '2025-09-06', 'Entregue', 4.9),
  (6, '2025-09-10', 'Entregue', 7.1),
  (7, '2025-09-14', 'Cancelado', 1.2);
""",
            "presets": [
                {
                    "label": ltext("JOIN · Pedidos com Cliente e Livros", "JOIN · Orders with Customer & Books"),
                    "query": "SELECT p.id_pedido, p.data_pedido, c.name AS cliente, l.titulo, ip.quantidade, ip.preco_unitario\nFROM pedido p\nJOIN cliente c ON c.id_cliente = p.id_cliente\nJOIN item_pedido ip ON ip.id_pedido = p.id_pedido\nJOIN livro l ON l.id_livro = ip.id_livro\nORDER BY p.id_pedido;",
                },
                {
                    "label": ltext("TP3 · Média de Entrega por Status", "TP3 · Avg Delivery Time by Status"),
                    "query": "SELECT status, COUNT(*) AS quantidade_pedidos, ROUND(AVG(tempo_entrega), 2) AS media_tempo_entrega\nFROM pedidos_diarios\nGROUP BY status;",
                },
                {
                    "label": ltext("TP3 · Entregas > 5 dias", "TP3 · Deliveries > 5 days"),
                    "query": "SELECT id_pedido, data_pedido, tempo_entrega, status\nFROM pedidos_diarios\nWHERE tempo_entrega > 5\nORDER BY tempo_entrega DESC;",
                },
                {
                    "label": ltext("AT · Faturamento por Cliente", "AT · Revenue per Customer"),
                    "query": "SELECT c.name AS cliente, COUNT(p.id_pedido) AS qtd_pedidos, SUM(p.valor_total) AS total_gasto\nFROM cliente c\nJOIN pedido p ON p.id_cliente = c.id_cliente\nGROUP BY c.id_cliente, c.name\nORDER BY total_gasto DESC;",
                },
            ],
        },
        "exercises": [],
    },
    {
        "id": "2025-25e3-at-sql-modelagem",
        "year": 2025,
        "term": "25E3",
        "block": ltext("Bloco Dados: Python, SQL e Modelagem", "Data Track: Python, SQL & Modeling"),
        "discipline": ltext("Modelagem Relacional e SQL", "Relational Modeling & SQL"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-09-30",
        "dateSource": "pdf",
        "repoName": "Infnet-Library",
        "repoUrl": "https://github.com/Phoenix7290/Infnet-Library",
        "title": ltext("Modelagem MER/DER — Clínica Médica, Locadora & Estacionamento (DR3)", "Relational MER/DER Modeling — Clinic, Car Rental & Parking (DR3)"),
        "objective": ltext(
            "Projetar diagramas MER/DER normalizados (chaves primárias, estrangeiras e tabelas associativas N:N como locacao_seguro) e executar consultas SQL analíticas em ambiente de dados.",
            "Design normalized MER/DER schemas (primary/foreign keys and N:N associative tables such as locacao_seguro) and execute analytical SQL queries.",
        ),
        "learned": ltext(
            "Resolução de relacionamentos N:N via tabela associativa com chave composta e separação entre reserva prévia e locação efetivada, validada agora com motor SQLite WASM em navegador.",
            "Resolving N:N relationships via composite-key junction tables and separating bookings from active rentals, now live-queryable via SQLite WASM.",
        ),
        "stack": ["SQL", "MER / DER", "Draw.io", "DBML", "SQLite WASM", "Jupyter / Deepnote"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/sql-modeling.json",
        "supportsMobileToggle": False,
        "sqlSandbox": {
            "schemaName": "locadora_clinica_dr3.sqlite (DR3 TP1 + AT)",
            "setupSql": """
CREATE TABLE cliente (
  id_cliente INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  cpf TEXT UNIQUE NOT NULL
);
CREATE TABLE carro (
  id_carro INTEGER PRIMARY KEY,
  placa TEXT UNIQUE NOT NULL,
  modelo TEXT NOT NULL,
  marca TEXT NOT NULL,
  categoria TEXT NOT NULL,
  preco_diaria REAL NOT NULL,
  disponivel INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE seguro (
  id_seguro INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  preco_adicional REAL NOT NULL
);
CREATE TABLE locacao (
  id_locacao INTEGER PRIMARY KEY,
  data_inicio TEXT NOT NULL,
  data_fim_prevista TEXT NOT NULL,
  valor_total REAL NOT NULL,
  status TEXT NOT NULL,
  id_cliente INTEGER REFERENCES cliente(id_cliente),
  id_carro INTEGER REFERENCES carro(id_carro)
);
CREATE TABLE locacao_seguro (
  id_locacao INTEGER REFERENCES locacao(id_locacao),
  id_seguro INTEGER REFERENCES seguro(id_seguro),
  PRIMARY KEY (id_locacao, id_seguro)
);
CREATE TABLE pagamento (
  id_pagamento INTEGER PRIMARY KEY,
  valor_pago REAL NOT NULL,
  data_pagamento TEXT NOT NULL,
  metodo TEXT NOT NULL,
  id_locacao INTEGER REFERENCES locacao(id_locacao)
);

INSERT INTO cliente VALUES
  (1, 'Lucas Almeida', '11122233344'),
  (2, 'Mariana Costa', '55566677788');

INSERT INTO carro VALUES
  (1, 'ABC1D23', 'Onix Plus', 'Chevrolet', 'Sedan', 149.90, 0),
  (2, 'EFG4H56', 'Compass', 'Jeep', 'SUV', 289.90, 1),
  (3, 'IJK7L89', 'HB20', 'Hyundai', 'Hatch', 129.90, 0);

INSERT INTO seguro VALUES
  (1, 'Cobertura Total', 45.00),
  (2, 'Assistência Vidros & Pneus', 22.50);

INSERT INTO locacao VALUES
  (10, '2025-09-10', '2025-09-15', 794.50, 'Ativa', 1, 1),
  (11, '2025-09-12', '2025-09-14', 282.30, 'Finalizada', 2, 3);

INSERT INTO locacao_seguro VALUES (10, 1), (10, 2), (11, 2);

INSERT INTO pagamento VALUES
  (1, 794.50, '2025-09-10', 'CARTAO', 10),
  (2, 282.30, '2025-09-14', 'PIX', 11);
""",
            "presets": [
                {
                    "label": ltext("JOIN N:N · Locações + Carros + Seguros", "N:N JOIN · Rentals + Cars + Insurance"),
                    "query": "SELECT l.id_locacao, cl.nome AS cliente, ca.modelo, l.status, GROUP_CONCAT(s.nome, ', ') AS seguros, l.valor_total\nFROM locacao l\nJOIN cliente cl ON cl.id_cliente = l.id_cliente\nJOIN carro ca ON ca.id_carro = l.id_carro\nLEFT JOIN locacao_seguro ls ON ls.id_locacao = l.id_locacao\nLEFT JOIN seguro s ON s.id_seguro = ls.id_seguro\nGROUP BY l.id_locacao;",
                },
                {
                    "label": ltext("Frota Disponível", "Available Fleet"),
                    "query": "SELECT placa, marca, modelo, categoria, preco_diaria\nFROM carro\nWHERE disponivel = 1;",
                },
                {
                    "label": ltext("Pagamentos por Método", "Payments by Method"),
                    "query": "SELECT metodo, COUNT(*) AS qtd, SUM(valor_pago) AS receita\nFROM pagamento\nGROUP BY metodo;",
                },
            ],
        },
        "exercises": [],
    },
    # ==================== 25E4 (Oct - Dec 2025) ====================
    {
        "id": "2025-25e4-pb-cashwave",
        "year": 2025,
        "term": "25E4",
        "block": ltext("Projeto de Bloco: Fundamentos de Dados", "Capstone Block: Data Foundations"),
        "discipline": ltext("PB Fundamentos de Dados — Módulo PDV/DB", "Data Foundations PB — POS/DB Stage"),
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2025-10-06",
        "dateSource": "git",
        "repoName": "CashWave",
        "repoUrl": "https://github.com/Phoenix7290/CashWave",
        "title": ltext("CashWave — Caixa de Supermercado com MySQL (Produtos, Vendas e Itens)", "CashWave — Supermarket POS with MySQL (Products, Sales & Line Items)"),
        "objective": ltext(
            "Implementar fluxo de caixa em Python conectado a banco relacional (produtos, vendas, itens_venda) com atualização automática de estoque e registro de itens vendidos.",
            "Implement a Python checkout workflow backed by relational tables (produtos, vendas, itens_venda) updating stock and line-item totals.",
        ),
        "learned": ltext(
            "Modelagem transacional de vendas e transição de persistência em memória para driver SQL dedicado; inclui também protótipo inicial de script SQL (pybooks_db) que evoluiu para o PyBooks.",
            "Transactional checkout modeling moving from memory to a dedicated SQL layer; also preserved the early pybooks_db SQL draft that evolved into PyBooks.",
        ),
        "stack": ["Python 3", "MySQL Connector", "SQLite WASM", "CLI"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/cashwave.json",
        "supportsMobileToggle": False,
        "sqlSandbox": {
            "schemaName": "supermercado_cashwave.sqlite (CashWave data/db.py)",
            "setupSql": """
CREATE TABLE produtos (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  quantidade INTEGER NOT NULL,
  preco REAL NOT NULL
);
CREATE TABLE vendas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  cliente_num INTEGER NOT NULL,
  total REAL NOT NULL
);
CREATE TABLE itens_venda (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  venda_id INTEGER REFERENCES vendas(id),
  produto_id INTEGER REFERENCES produtos(id),
  quantidade INTEGER NOT NULL,
  preco_unitario REAL NOT NULL,
  preco_total REAL NOT NULL
);

INSERT INTO produtos VALUES
  (1, 'Arroz 5kg', 42, 27.90),
  (2, 'Feijão Preto 1kg', 65, 8.50),
  (3, 'Café Torrado 500g', 28, 18.90),
  (4, 'Leite Integral 1L', 90, 5.40);

INSERT INTO vendas (id, cliente_num, total) VALUES
  (1, 101, 44.90),
  (2, 102, 48.60);

INSERT INTO itens_venda (venda_id, produto_id, quantidade, preco_unitario, preco_total) VALUES
  (1, 1, 1, 27.90, 27.90),
  (1, 2, 2, 8.50, 17.00),
  (2, 3, 2, 18.90, 37.80),
  (2, 4, 2, 5.40, 10.80);
""",
            "presets": [
                {
                    "label": ltext("JOIN · Itens por Venda", "JOIN · Line Items per Sale"),
                    "query": "SELECT v.id AS venda, v.cliente_num, p.nome, iv.quantidade, iv.preco_unitario, iv.preco_total\nFROM itens_venda iv\nJOIN vendas v ON v.id = iv.venda_id\nJOIN produtos p ON p.id = iv.produto_id;",
                },
                {
                    "label": ltext("Estoque Atual de Produtos", "Current Product Inventory"),
                    "query": "SELECT id, nome, quantidade, preco FROM produtos ORDER BY preco DESC;",
                },
            ],
        },
        "exercises": [],
    },
    {
        "id": "2025-25e4-pb-pipulse",
        "year": 2025,
        "term": "25E4",
        "block": ltext("Projeto de Bloco: Fundamentos de Dados", "Capstone Block: Data Foundations"),
        "discipline": ltext("PB Fundamentos de Dados — Protótipo Flask", "Data Foundations PB — Flask Prototype"),
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2025-11-05",
        "dateSource": "git",
        "repoName": "PiPulse",
        "repoUrl": "https://github.com/Phoenix7290/PiPulse",
        "title": ltext("PiPulse — Gerenciador de Tarefas Dual-Mode (CLI + Flask Templates)", "PiPulse — Dual-Mode Task Manager (CLI + Flask Templates)"),
        "objective": ltext(
            "Unificar regras de negócio de tarefas em módulo core/tasks.py consumido tanto pela interface de terminal (main.py) quanto por aplicação Web em Flask (app.py).",
            "Unify task management logic inside core/tasks.py shared between a terminal driver (main.py) and a Flask web interface (app.py).",
        ),
        "learned": ltext(
            "Desacoplamento da camada core/ das camadas de apresentação (CLI e Jinja2), preparando o terreno arquitetural para migrar o armazenamento de memória para SQL.",
            "Decoupling core/ business rules from presentation layers (CLI vs Jinja2 templates) as an architectural bridge before adding SQL persistence.",
        ),
        "stack": ["Python 3", "Flask", "Jinja2", "CLI"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/pipulse.json",
        "supportsMobileToggle": False,
        "endpoints": [
            {
                "method": "GET",
                "path": "/",
                "statusCode": 200,
                "description": ltext("Renderiza templates/index.html com a lista de tarefas gerenciadas por core/tasks.py.", "Renders templates/index.html listing active tasks from core/tasks.py."),
                "sampleResponse": '{\n  "template": "index.html",\n  "tasks": [{ "id": 1, "description": "Modelar PostgreSQL", "urgency": "Alta", "done": false }]\n}',
            },
            {
                "method": "POST",
                "path": "/add",
                "statusCode": 302,
                "description": ltext("Recebe formulário description, deadline e urgency via POST e redireciona para /.", "Accepts description, deadline, and urgency via form POST and redirects to /."),
                "samplePayload": '{\n  "description": "Criar consultas SQL",\n  "deadline": "2025-11-12",\n  "urgency": "Alta"\n}',
                "sampleResponse": '{\n  "redirect": "/",\n  "flash": "Tarefa adicionada com sucesso!"\n}',
            },
            {
                "method": "POST",
                "path": "/mark/1",
                "statusCode": 302,
                "description": ltext("Marca a tarefa informada como concluída e atualiza a lista.", "Marks the target task ID as completed and redirects."),
                "sampleResponse": '{\n  "task_id": 1,\n  "completed": true,\n  "redirect": "/"\n}',
            },
        ],
        "exercises": [],
    },
    {
        "id": "2025-25e4-pb-pybooks",
        "year": 2025,
        "term": "25E4",
        "block": ltext("Projeto de Bloco: Fundamentos de Dados", "Capstone Block: Data Foundations"),
        "discipline": ltext("PB Fundamentos de Dados — Sistema Final (TP1–TP5 + AT)", "Data Foundations PB — Final System (TP1–TP5 + AT)"),
        "kind": "case-study",
        "assessmentType": "PB",
        "date": "2025-12-05",
        "dateSource": "git",
        "repoName": "PyBooks",
        "repoUrl": "https://github.com/Phoenix7290/PyBooks",
        "title": ltext("PyBooks — Catalogador de Livros com Flask, SQL, SQLAlchemy e Web Scraping", "PyBooks — Book Cataloger with Flask, SQL, SQLAlchemy & Web Scraping"),
        "objective": ltext(
            "Evoluir o sistema completo do Projeto de Bloco em 5 entregas (TP1–TP5 + AT): aplicação Flask/CLI, scripts SQL analíticos, ORM SQLAlchemy com upsert/delete em lote e crawler com tabelas de auditoria (scraped_pages / scraping_errors).",
            "Build the full Data Foundations capstone across 5 milestones (TP1–TP5 + AT): Flask/CLI app, analytical SQL queries, SQLAlchemy bulk upsert/delete, and web scraper with audit tables (scraped_pages / scraping_errors).",
        ),
        "learned": ltext(
            "Consolidação de joins (INNER/LEFT JOIN), modelagem N:N (book_authors) e persistência estruturada de erros de raspagem no PostgreSQL/MySQL.",
            "Mastering INNER/LEFT JOIN analytics, N:N book_authors modeling, and structured audit logging of web scraping results in PostgreSQL/MySQL.",
        ),
        "stack": ["Python 3", "Flask", "PostgreSQL / MySQL", "SQLAlchemy", "Web Scraping", "SQLite WASM"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/pybooks.json",
        "supportsMobileToggle": False,
        "sqlSandbox": {
            "schemaName": "pybooks_db.sqlite (PyBooks TP2 + TP3 + TP5)",
            "setupSql": """
CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  username TEXT UNIQUE NOT NULL,
  role TEXT NOT NULL,
  department TEXT,
  salary REAL DEFAULT 0.0,
  join_date TEXT NOT NULL,
  email TEXT,
  active INTEGER DEFAULT 1
);
CREATE TABLE books (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  description TEXT,
  genre TEXT,
  status TEXT DEFAULT 'to_read',
  user_id INTEGER REFERENCES users(id)
);
CREATE TABLE scraped_pages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  url TEXT NOT NULL UNIQUE,
  title_extracted TEXT,
  scraped_at TEXT,
  status_code INTEGER,
  success INTEGER DEFAULT 0,
  error_message TEXT
);

INSERT INTO users (id, name, username, role, department, salary, join_date, email, active) VALUES
  (1, 'Alice Johnson', 'alicej', 'admin', 'fiction', 5000.00, '2023-01-15', 'alice@example.com', 1),
  (2, 'Bob Smith', 'bobs', 'user', 'non-fiction', 3000.00, '2023-02-20', 'bob@example.com', 1),
  (3, 'Carol Davis', 'carold', 'librarian', 'tech', 4000.00, '2023-03-10', 'carol@example.com', 1),
  (4, 'David Wilson', 'davidw', 'user', 'fiction', 2500.00, '2023-04-05', 'david@example.com', 0),
  (5, 'Ivy Harris', 'ivyh', 'admin', 'tech', 6000.00, '2024-09-14', 'ivy@example.com', 1);

INSERT INTO books (id, title, description, genre, status, user_id) VALUES
  (1, 'O Senhor dos Anéis', 'Clássico de fantasia épica', 'Fantasy', 'read', 1),
  (2, 'Clean Architecture', 'Design de sistemas sustentáveis', 'Tech', 'reading', 3),
  (3, 'Database Internals', 'Motores de armazenamento e B-Trees', 'Tech', 'to_read', 5);

INSERT INTO scraped_pages (url, title_extracted, scraped_at, status_code, success, error_message) VALUES
  ('https://books.example.com/lotr', 'O Senhor dos Anéis', '2025-12-02 18:10:00', 200, 1, NULL),
  ('https://books.example.com/db-internals', 'Database Internals', '2025-12-02 18:11:00', 200, 1, NULL),
  ('https://books.example.com/broken', NULL, '2025-12-02 18:12:00', 404, 0, 'HTTP 404 Not Found');
""",
            "presets": [
                {
                    "label": ltext("TP5 · Livros + Páginas Raspadas + Usuário", "TP5 · Books + Scraped Pages + User"),
                    "query": "SELECT b.title, b.genre, sp.url, sp.scraped_at, u.name AS adicionado_por\nFROM books b\nJOIN scraped_pages sp ON sp.title_extracted = b.title\nJOIN users u ON b.user_id = u.id\nWHERE sp.success = 1\nORDER BY sp.scraped_at DESC;",
                },
                {
                    "label": ltext("TP3 · LEFT JOIN Usuários e Livros", "TP3 · LEFT JOIN Users & Books"),
                    "query": "SELECT u.id, u.name, u.role, COALESCE(b.title, 'Sem livros') AS livro\nFROM users u\nLEFT JOIN books b ON u.id = b.user_id\nORDER BY u.id;",
                },
                {
                    "label": ltext("TP2 · Salário Médio por Cargo", "TP2 · Average Salary by Role"),
                    "query": "SELECT role, COUNT(*) AS qtd, ROUND(AVG(salary), 2) AS avg_salary\nFROM users\nGROUP BY role\nORDER BY avg_salary DESC;",
                },
            ],
        },
        "exercises": [
            {"id": "tp1", "label": ltext("TP1 · App Flask & Console", "TP1 · Flask App & Console"), "objective": ltext("CRUD inicial de livros com rotas Flask e interface CLI.", "Initial book CRUD with Flask routes and CLI interface."), "tags": ["Flask", "Python"]},
            {"id": "tp2", "label": ltext("TP2 · DDL e Queries SQL", "TP2 · SQL DDL & Queries"), "objective": ltext("Criação das tabelas users e books e 15 consultas com filtros, ORDER BY e GROUP BY.", "Users/books schema and 15 queries with filters, ORDER BY, and GROUP BY."), "tags": ["SQL", "PostgreSQL"]},
            {"id": "tp3", "label": ltext("TP3 · JOINs & SQLAlchemy Dict/List", "TP3 · JOINs & SQLAlchemy Dict/List"), "objective": ltext("Consultas INNER/LEFT/RIGHT JOIN e mapeamento ORM com SQLAlchemy.", "INNER/LEFT/RIGHT JOIN queries and SQLAlchemy ORM scripts."), "tags": ["JOIN", "SQLAlchemy"]},
            {"id": "tp4", "label": ltext("TP4 · Upsert e Delete em Massa", "TP4 · Bulk Upsert & Delete"), "objective": ltext("Operações em lote com SQLAlchemy para manutenção do catálogo.", "Batch upsert and bulk delete operations with SQLAlchemy."), "tags": ["SQLAlchemy", "Batch"]},
            {"id": "tp5", "label": ltext("TP5 · Scraping & Auditoria SQL", "TP5 · Scraping & SQL Audit"), "objective": ltext("Extrator scrapper.py integrado às tabelas scraped_pages, scraping_errors e book_authors.", "Web scraper integrated with scraped_pages, scraping_errors, and book_authors tables."), "tags": ["Scraping", "SQL"]},
        ],
    },
    {
        "id": "2025-25e4-at-pythondata",
        "year": 2025,
        "term": "25E4",
        "block": ltext("Bloco Dados: Python, SQL e Modelagem", "Data Track: Python, SQL & Modeling"),
        "discipline": ltext("Python Para Dados", "Python for Data"),
        "kind": "case-study",
        "assessmentType": "AT",
        "date": "2025-12-09",
        "dateSource": "git",
        "repoName": "AT-PythonData",
        "repoUrl": "https://github.com/Phoenix7290/AT-PythonData",
        "title": ltext("AT Python Para Dados — Pipeline Completo HTML -> CSV/JSON/Pandas -> Excel & SQL", "Python for Data AT — End-to-End Pipeline HTML -> CSV/JSON/Pandas -> Excel & SQL"),
        "objective": ltext(
            "Construir um pipeline ETL modular em 12 etapas encadeadas via data_store em memória: raspagem HTML (BeautifulSoup), dedup em dicionários, exportação CSV/JSON, leitura parcial e filtragem com Pandas, Excel e persistência SQLite (ex09_sql.py).",
            "Build a 12-stage modular ETL pipeline wired through an in-memory data_store: HTML parsing (BeautifulSoup), dictionary deduplication, CSV/JSON exports, Pandas partial reads & filtering, Excel output, and SQLite persistence (ex09_sql.py).",
        ),
        "learned": ltext(
            "Encadeamento resiliente de etapas ETL com fallback para arquivos já persistidos (dados_scraping.csv / dados_scraping.json) e separação diagnóstica entre código legado (ex10_diagnose) e correção segura (ex11_fix_csv).",
            "Resilient ETL stage chaining with persisted fallbacks (dados_scraping.csv / dados_scraping.json) and diagnostic isolation between legacy issues and fixed CSV parsing.",
        ),
        "stack": ["Python 3", "BeautifulSoup4", "Pandas", "SQLAlchemy", "SQLite WASM", "OpenPyXL"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/at-pythondata.json",
        "supportsMobileToggle": False,
        "sqlSandbox": {
            "schemaName": "pipeline.db (AT-PythonData ex09_sql.py)",
            "setupSql": """
CREATE TABLE tabela_scraping (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  categoria TEXT NOT NULL,
  conteudo TEXT NOT NULL,
  origem TEXT NOT NULL
);

INSERT INTO tabela_scraping (categoria, conteudo, origem) VALUES
  ('Platforms', 'Arcade video game, Game console, Home console, Handheld console, Linux, Mac, Virtual reality game', 'dados_scraping.json'),
  ('Genres', 'Action, Platformer, Shooter, Action-adventure, Adventure, Casual, Role-playing, Simulation, Strategy', 'dados_scraping.json'),
  ('Lists', 'Arcade games, Highest-grossing, Best-selling games, Game of the Year, Negative reception', 'dados_scraping.json'),
  ('Development', 'Producer, Developer, Designer, Artist, Programmer, Level design, Engine, AI, Graphics, Testing', 'dados_scraping.json'),
  ('Related', 'Adaptations, History', 'dados_scraping.json');
""",
            "presets": [
                {
                    "label": ltext("Ex09 · Consultar tabela_scraping", "Ex09 · Query tabela_scraping"),
                    "query": "SELECT id, categoria, LENGTH(conteudo) AS tamanho_texto, conteudo FROM tabela_scraping;",
                },
                {
                    "label": ltext("Filtrar por termo 'Game'", "Filter containing 'Game'"),
                    "query": "SELECT categoria, conteudo FROM tabela_scraping WHERE conteudo LIKE '%game%' OR conteudo LIKE '%Game%';",
                },
            ],
        },
        "exercises": [
            {"id": "ex01", "label": ltext("Ex01 · Download HTML", "Ex01 · Download HTML"), "objective": ltext("Requisição HTTP com User-Agent para salvar pagina_original.html.", "HTTP fetch with browser User-Agent storing pagina_original.html."), "tags": ["HTTP"]},
            {"id": "ex02", "label": ltext("Ex02 · Parse Tabela HTML", "Ex02 · Parse HTML Table"), "objective": ltext("Extração da primeira tabela com BeautifulSoup em lista de dicts.", "Extracting HTML table rows with BeautifulSoup into dicts."), "tags": ["BS4"]},
            {"id": "ex03", "label": ltext("Ex03 · Dicionário & Duplicatas", "Ex03 · Dict & Duplicates"), "objective": ltext("Indexação por coluna-chave com detecção de duplicatas.", "Column-keyed indexing with duplicate tracking."), "tags": ["Dict"]},
            {"id": "ex04", "label": ltext("Ex04 · Exportar CSV", "Ex04 · Export CSV"), "objective": ltext("Escrita estruturada usando módulo csv padrão.", "Structured export with Python's csv module."), "tags": ["CSV"]},
            {"id": "ex05", "label": ltext("Ex05 · Exportar & Validar JSON", "Ex05 · Export & Validate JSON"), "objective": ltext("Serialização JSON com reabertura e carga inicial em DataFrame.", "JSON serialization and reload validation into DataFrame."), "tags": ["JSON"]},
            {"id": "ex06", "label": ltext("Ex06 · CSV Parcial Pandas", "Ex06 · Partial CSV Pandas"), "objective": ltext("Leitura seletiva via usecols e ordenação com Pandas.", "Selective CSV loading with Pandas usecols and sorting."), "tags": ["Pandas"]},
            {"id": "ex07", "label": ltext("Ex07 · Filtro & Snake Case", "Ex07 · Filter & Snake Case"), "objective": ltext("Normalização de nomes de coluna em snake_case e filtragem.", "Snake-case column normalization and row filtering."), "tags": ["Pandas"]},
            {"id": "ex08", "label": ltext("Ex08 · Exportar Excel", "Ex08 · Export Excel"), "objective": ltext("Geração de planilha Excel para revisão.", "Spreadsheet generation via OpenPyXL/Pandas."), "tags": ["Excel"]},
            {"id": "ex09", "label": ltext("Ex09 · Persistência SQLite", "Ex09 · SQLite Persistence"), "objective": ltext("Gravação do DataFrame na tabela tabela_scraping em pipeline.db.", "Persisting DataFrame to tabela_scraping inside pipeline.db."), "tags": ["SQLite", "SQLAlchemy"]},
            {"id": "ex10", "label": ltext("Ex10 · Diagnóstico de Script", "Ex10 · Script Diagnosis"), "objective": ltext("Análise não-destrutiva de falhas em CSV malformado.", "Non-destructive diagnosis of malformed CSV bugs."), "tags": ["Debug"]},
            {"id": "ex11", "label": ltext("Ex11 · Correção Segura CSV", "Ex11 · Safe CSV Fix"), "objective": ltext("Tratamento robusto de strings CSV e colunas ausentes.", "Robust string-CSV parsing and missing-column guard."), "tags": ["Clean Data"]},
            {"id": "ex12", "label": ltext("Ex12 · Pipeline Completo", "Ex12 · Full Pipeline"), "objective": ltext("Orquestração ponta a ponta com relatório final no console.", "End-to-end execution orchestrating report summary."), "tags": ["ETL"]},
        ],
    },
    {
        "id": "2025-25e4-ext-newsanalyser",
        "year": 2025,
        "term": "25E4",
        "block": ltext("Projetos Interdisciplinares & IA Local", "Interdisciplinary Projects & Local AI"),
        "discipline": ltext("Agentes de IA Locais com Ollama & LangChain", "Local AI Agents with Ollama & LangChain"),
        "kind": "case-study",
        "assessmentType": "EXT",
        "date": "2025-12-18",
        "dateSource": "git",
        "repoName": "NewsAnalyser",
        "repoUrl": "https://github.com/Phoenix7290/NewsAnalyser",
        "title": ltext("NewsAnalyser — Agente Verificador de Fatos Local (Ollama + LangChain + Streamlit)", "NewsAnalyser — Local AI Fact-Checker Agent (Ollama + LangChain + Streamlit)"),
        "objective": ltext(
            "Desenvolver protótipo de agente de IA 100% local com Streamlit, LangChain e Ollama alternando entre estratégias ReAct e Plan-and-Execute para checagem de notícias via DuckDuckGo e Wikipedia.",
            "Build a 100% local AI fact-checking prototype using Streamlit, LangChain, and Ollama supporting both ReAct and Plan-and-Execute strategies with DuckDuckGo and Wikipedia tools.",
        ),
        "learned": ltext(
            "Comparação prática entre ReAct (baixa latência) e Plan-and-Execute (maior estabilidade com modelos locais compactos), mantendo privacidade sem enviar consultas para APIs externas pagas.",
            "Practical comparison between ReAct (lower latency) and Plan-and-Execute (higher reliability on compact local LLMs), keeping inference private without paid cloud LLM calls.",
        ),
        "stack": ["Python 3", "Ollama", "LangChain", "Streamlit", "ReAct / Plan-and-Execute"],
        "demoStatus": "cataloged",
        "codeIndexUrl": "/code-index/2025/newsanalyser.json",
        "supportsMobileToggle": False,
        "endpoints": [
            {
                "method": "POST",
                "path": "/agent/load_agent?strategy=zero_shot_react",
                "statusCode": 200,
                "description": ltext("Carrega AgentExecutor com ChatOllama local, DuckDuckGo e Wikipedia.", "Instantiates AgentExecutor wired to local ChatOllama, DuckDuckGo, and Wikipedia."),
                "samplePayload": '{\n  "model_name": "llama3",\n  "strategy": "zero_shot_react",\n  "tools": ["ddg-search", "wikipedia"]\n}',
                "sampleResponse": '{\n  "mode": "ReAct",\n  "ollamaBaseUrl": "http://localhost:11434",\n  "answer": "Resumo factual com fontes cruzadas DuckDuckGo + Wikipedia."\n}',
            },
            {
                "method": "POST",
                "path": "/agent/load_agent?strategy=plan_and_solve",
                "statusCode": 200,
                "description": ltext("Usa PlanAndExecute (Planner + Executor) recomendado para raciocínio multi-etapa em modelos locais.", "Uses PlanAndExecute (Planner + Executor) for multi-step reasoning on local models."),
                "samplePayload": '{\n  "model_name": "llama3",\n  "strategy": "plan_and_solve",\n  "tools": ["ddg-search", "wikipedia"]\n}',
                "sampleResponse": '{\n  "mode": "PlanAndExecute",\n  "steps": ["1. Buscar fontes recentes", "2. Conferir contexto na Wikipedia", "3. Consolidar veredito"]\n}',
            },
        ],
        "exercises": [],
    },
]

for item in WORKS:
    out_path = os.path.join(WORKS_DIR, f"{item['id']}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(item, f, indent=2, ensure_ascii=False)
    print(f"wrote {out_path}")

print(f"Total 2025 works generated: {len(WORKS)}")
