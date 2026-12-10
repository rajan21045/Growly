ROADMAP_ORDER = [
    "frontend-web",
    "backend-web",
    "full-stack-web",
    "mobile-apps",
]

ROADMAPS = {
    "frontend-web": {
        "title": "Frontend Web Development",
        "summary": "Build accessible, responsive websites from web basics and HTML/CSS/JS up to a modern frontend framework.",
        "guidance": "Follow the green main path from top to bottom. Git & GitHub can be learned in parallel, and when you reach frameworks, pick just one option.",
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "TypeScript",
            "React",
            "Vue",
            "Angular",
            "Git",
            "Tailwind CSS",
            "Frontend",
        ],
        "canvas": {"width": 940, "height": 840},
        "nodes": [
            {
                "key": "internet-basics",
                "topic": "Internet basics",
                "kind": "main",
                "x": 360,
                "y": 36,
                "w": 220,
                "h": 58,
                "explanation": "Understand how browsers, URLs, servers, and HTTP work together to load web pages.",
                "prerequisites": [],
                "resources": [
                    {
                        "title": "MDN: How the web works",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/How_the_web_works",
                    },
                    {
                        "title": "MDN: Overview of HTTP",
                        "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview",
                    },
                ],
                "project": "Trace what happens from typing a URL in your browser to seeing a page render.",
            },
            {
                "key": "http-dns",
                "topic": "HTTP, DNS & hosting",
                "kind": "optional",
                "x": 660,
                "y": 41,
                "w": 190,
                "h": 48,
                "explanation": "Explore domain names, DNS lookups, status codes, and how static websites are hosted.",
                "prerequisites": ["internet-basics"],
                "resources": [
                    {
                        "title": "MDN: What is a domain name?",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name",
                    },
                ],
                "project": "Use browser DevTools Network tab to inspect status codes and headers on a site.",
            },
            {
                "key": "html",
                "topic": "HTML",
                "kind": "main",
                "x": 360,
                "y": 144,
                "w": 220,
                "h": 58,
                "explanation": "Structure content using semantic elements, headings, links, images, forms, and accessible labels.",
                "prerequisites": ["internet-basics"],
                "resources": [
                    {
                        "title": "MDN: Structuring content with HTML",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content",
                    },
                ],
                "project": "Build a personal bio and contact form using semantic HTML.",
            },
            {
                "key": "css",
                "topic": "CSS",
                "kind": "main",
                "x": 360,
                "y": 252,
                "w": 220,
                "h": 58,
                "explanation": "Style pages with the box model, typography, Flexbox, CSS Grid, and responsive media queries.",
                "prerequisites": ["html"],
                "resources": [
                    {
                        "title": "MDN: CSS styling basics",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics",
                    },
                    {
                        "title": "MDN: CSS layout",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout",
                    },
                ],
                "project": "Turn your profile page into a responsive layout for both mobile and desktop.",
            },
            {
                "key": "tailwind-sass",
                "topic": "Tailwind CSS / Sass",
                "kind": "optional",
                "x": 80,
                "y": 257,
                "w": 195,
                "h": 48,
                "explanation": "Optional CSS helpers once you know core CSS: utility classes with Tailwind or variables/nesting with Sass.",
                "prerequisites": ["css"],
                "resources": [
                    {
                        "title": "Tailwind CSS docs",
                        "url": "https://tailwindcss.com/docs",
                    },
                ],
                "project": "Recreate a simple card layout using utility classes.",
            },
            {
                "key": "javascript",
                "topic": "JavaScript",
                "kind": "main",
                "x": 360,
                "y": 360,
                "w": 220,
                "h": 58,
                "explanation": "Learn variables, functions, arrays, objects, DOM manipulation, events, and Fetch API requests.",
                "prerequisites": ["html", "css"],
                "resources": [
                    {
                        "title": "MDN: Dynamic scripting with JavaScript",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting",
                    },
                ],
                "project": "Build an interactive to-do list with add, filter, and complete actions.",
            },
            {
                "key": "typescript",
                "topic": "TypeScript",
                "kind": "optional",
                "x": 660,
                "y": 365,
                "w": 190,
                "h": 48,
                "explanation": "Add static types on top of JavaScript to catch bugs early in larger frontend apps.",
                "prerequisites": ["javascript"],
                "resources": [
                    {
                        "title": "TypeScript handbook",
                        "url": "https://www.typescriptlang.org/docs/handbook/intro.html",
                    },
                ],
                "project": "Add interfaces and typed functions to a small JavaScript utility.",
            },
            {
                "key": "git-github",
                "topic": "Git & GitHub",
                "kind": "main",
                "parallel": True,
                "parallel_note": "Learn alongside HTML/CSS/JS",
                "x": 360,
                "y": 468,
                "w": 220,
                "h": 58,
                "explanation": "Track code changes with commits, branches, and pull requests, and publish projects on GitHub.",
                "prerequisites": ["html"],
                "resources": [
                    {
                        "title": "GitHub: Git handbook",
                        "url": "https://guides.github.com/introduction/git-handbook/",
                    },
                    {
                        "title": "Git official book (basics)",
                        "url": "https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository",
                    },
                ],
                "project": "Push your portfolio project to a GitHub repository using feature branches.",
            },
            {
                "key": "react",
                "topic": "React",
                "kind": "choice",
                "choice_group": "frontend-framework",
                "choice_label": "Popular choice",
                "x": 110,
                "y": 598,
                "w": 200,
                "h": 58,
                "explanation": "Build component-based interfaces with props, state, hooks, and ecosystem tooling. Pick one framework rather than learning all three.",
                "prerequisites": ["javascript", "git-github"],
                "resources": [
                    {
                        "title": "React: Quick start",
                        "url": "https://react.dev/learn",
                    },
                ],
                "project": "Build a searchable project gallery using reusable React components.",
            },
            {
                "key": "vue",
                "topic": "Vue.js",
                "kind": "choice",
                "choice_group": "frontend-framework",
                "choice_label": "Alternative",
                "x": 370,
                "y": 598,
                "w": 200,
                "h": 58,
                "explanation": "An approachable component framework with single-file templates and reactive state. Pick one framework rather than learning all three.",
                "prerequisites": ["javascript", "git-github"],
                "resources": [
                    {
                        "title": "Vue: Introduction",
                        "url": "https://vuejs.org/guide/introduction.html",
                    },
                ],
                "project": "Create a reactive filterable catalogue with Vue components.",
            },
            {
                "key": "angular",
                "topic": "Angular",
                "kind": "choice",
                "choice_group": "frontend-framework",
                "choice_label": "Alternative",
                "x": 630,
                "y": 598,
                "w": 200,
                "h": 58,
                "explanation": "A structured TypeScript-first frontend framework with built-in routing and forms. Pick one framework rather than learning all three.",
                "prerequisites": ["javascript", "git-github"],
                "resources": [
                    {
                        "title": "Angular: Essentials",
                        "url": "https://angular.dev/essentials",
                    },
                ],
                "project": "Build a multi-view task tracker with Angular components and routing.",
            },
            {
                "key": "build-testing",
                "topic": "Vite, linting & testing",
                "kind": "optional",
                "x": 365,
                "y": 726,
                "w": 210,
                "h": 50,
                "explanation": "Optional next steps once comfortable with a framework: Vite dev server/bundling, ESLint/Prettier, and basic UI tests.",
                "prerequisites": ["react"],
                "resources": [
                    {
                        "title": "Vite: Getting started",
                        "url": "https://vite.dev/guide/",
                    },
                    {
                        "title": "Vitest guide",
                        "url": "https://vitest.dev/guide/",
                    },
                ],
                "project": "Add ESLint formatting and one component test to your framework app.",
            },
        ],
        "edges": [
            {"from": "internet-basics", "to": "http-dns", "style": "optional", "from_side": "right", "to_side": "left"},
            {"from": "internet-basics", "to": "html", "style": "main"},
            {"from": "html", "to": "css", "style": "main"},
            {"from": "css", "to": "tailwind-sass", "style": "optional", "from_side": "left", "to_side": "right"},
            {"from": "css", "to": "javascript", "style": "main"},
            {"from": "javascript", "to": "typescript", "style": "optional", "from_side": "right", "to_side": "left"},
            {"from": "javascript", "to": "git-github", "style": "parallel"},
            {"from": "git-github", "to": "react", "style": "choice"},
            {"from": "git-github", "to": "vue", "style": "choice"},
            {"from": "git-github", "to": "angular", "style": "choice"},
            {"from": "react", "to": "build-testing", "style": "optional"},
            {"from": "vue", "to": "build-testing", "style": "optional"},
            {"from": "angular", "to": "build-testing", "style": "optional"},
        ],
        "groups": [
            {
                "title": "Choose ONE frontend framework",
                "subtitle": "Pick one option based on your preference or target internships.",
                "x": 85,
                "y": 556,
                "w": 770,
                "h": 116,
            }
        ],
    },
    "backend-web": {
        "title": "Backend Web Development",
        "summary": "Choose one server language and framework, then master databases, REST APIs, and authentication.",
        "guidance": "Choose one starting language (Python or JavaScript/Node.js) and its matching framework, then follow the shared backend core path.",
        "skills": [
            "Python",
            "Django",
            "Node.js",
            "Express",
            "JavaScript",
            "SQL",
            "Database",
            "API",
            "REST",
            "Authentication",
            "Backend",
        ],
        "canvas": {"width": 940, "height": 840},
        "nodes": [
            {
                "key": "python-lang",
                "topic": "Python",
                "kind": "choice",
                "choice_group": "backend-language",
                "choice_label": "Pick one language",
                "x": 205,
                "y": 62,
                "w": 205,
                "h": 58,
                "explanation": "A clear, beginner-friendly language widely used for web backends, automation, and data.",
                "prerequisites": [],
                "resources": [
                    {"title": "Python official tutorial", "url": "https://docs.python.org/3/tutorial/"},
                ],
                "project": "Write a small Python script to parse and summarize a CSV file.",
            },
            {
                "key": "js-lang",
                "topic": "JavaScript (Node.js)",
                "kind": "choice",
                "choice_group": "backend-language",
                "choice_label": "Alternative",
                "x": 530,
                "y": 62,
                "w": 205,
                "h": 58,
                "explanation": "Use JavaScript on the server with Node.js—handy if you already learned JavaScript for the frontend.",
                "prerequisites": [],
                "resources": [
                    {"title": "Node.js: Introduction", "url": "https://nodejs.org/en/learn/getting-started/introduction-to-nodejs"},
                ],
                "project": "Build a Node.js script that reads and updates a JSON file.",
            },
            {
                "key": "git-cli",
                "topic": "Git & terminal basics",
                "kind": "optional",
                "parallel": True,
                "parallel_note": "Learn anytime",
                "x": 40,
                "y": 196,
                "w": 185,
                "h": 50,
                "explanation": "Comfortable command-line navigation, virtual environments, and Git version control.",
                "prerequisites": [],
                "resources": [
                    {"title": "MDN: Command line crash course", "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line"},
                ],
                "project": "Initialize a Git repo with a .gitignore and virtual environment.",
            },
            {
                "key": "language-basics",
                "topic": "Language basics",
                "kind": "main",
                "x": 360,
                "y": 192,
                "w": 220,
                "h": 58,
                "explanation": "Master functions, loops, collections, modules, package managers, error handling, and async basics in your chosen language.",
                "prerequisites": ["python-lang"],
                "resources": [
                    {"title": "Python tutorial: Data structures", "url": "https://docs.python.org/3/tutorial/datastructures.html"},
                    {"title": "MDN: Asynchronous JavaScript", "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS"},
                ],
                "project": "Create a command-line contact book with search and JSON save/load.",
            },
            {
                "key": "django-framework",
                "topic": "Django",
                "kind": "choice",
                "choice_group": "backend-framework",
                "choice_label": "If Python",
                "x": 205,
                "y": 328,
                "w": 205,
                "h": 58,
                "explanation": "Batteries-included Python framework with models, ORM, routing, templates, forms, and admin built in.",
                "prerequisites": ["language-basics"],
                "resources": [
                    {"title": "Django official tutorial", "url": "https://docs.djangoproject.com/en/stable/intro/tutorial01/"},
                ],
                "project": "Build a notes app with create, edit, and delete views.",
            },
            {
                "key": "node-express",
                "topic": "Node.js & Express",
                "kind": "choice",
                "choice_group": "backend-framework",
                "choice_label": "If JavaScript",
                "x": 530,
                "y": 328,
                "w": 205,
                "h": 58,
                "explanation": "Minimalist Node.js web framework for routing, middleware, and REST endpoints.",
                "prerequisites": ["language-basics"],
                "resources": [
                    {"title": "Express getting started", "url": "https://expressjs.com/en/starter/hello-world.html"},
                ],
                "project": "Create an Express server with CRUD routes for a study-task list.",
            },
            {
                "key": "databases",
                "topic": "Databases & SQL",
                "kind": "main",
                "x": 360,
                "y": 462,
                "w": 220,
                "h": 58,
                "explanation": "Model relational tables, foreign keys, queries, indexes, and schema migrations with SQLite or PostgreSQL.",
                "prerequisites": ["django-framework"],
                "resources": [
                    {"title": "SQLBolt interactive lessons", "url": "https://sqlbolt.com/"},
                    {"title": "Django: Models", "url": "https://docs.djangoproject.com/en/stable/topics/db/models/"},
                ],
                "project": "Store users and tasks in linked database tables with search filtering.",
            },
            {
                "key": "caching-orm",
                "topic": "PostgreSQL & caching",
                "kind": "optional",
                "x": 675,
                "y": 467,
                "w": 195,
                "h": 48,
                "explanation": "Optional deeper dive into production PostgreSQL queries, indexing, and Redis caching.",
                "prerequisites": ["databases"],
                "resources": [
                    {"title": "PostgreSQL tutorial", "url": "https://www.postgresql.org/docs/current/tutorial.html"},
                ],
                "project": "Inspect query plans and add an index on a frequently filtered column.",
            },
            {
                "key": "apis",
                "topic": "APIs (REST & JSON)",
                "kind": "main",
                "x": 360,
                "y": 574,
                "w": 220,
                "h": 58,
                "explanation": "Design clean endpoints using HTTP methods, status codes, JSON serialization, and input validation.",
                "prerequisites": ["databases"],
                "resources": [
                    {"title": "Django REST framework quickstart", "url": "https://www.django-rest-framework.org/tutorial/quickstart/"},
                    {"title": "MDN: HTTP request methods", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods"},
                ],
                "project": "Expose paginated JSON endpoints with proper 400/404 validation errors.",
            },
            {
                "key": "authentication",
                "topic": "Authentication & security",
                "kind": "main",
                "x": 360,
                "y": 686,
                "w": 220,
                "h": 58,
                "explanation": "Protect user accounts and routes using password hashing, sessions or JWT tokens, CSRF protection, and role checks.",
                "prerequisites": ["apis"],
                "resources": [
                    {"title": "Django authentication overview", "url": "https://docs.djangoproject.com/en/stable/topics/auth/"},
                    {"title": "OWASP Top 10", "url": "https://owasp.org/www-project-top-ten/"},
                ],
                "project": "Add login, permissions, and owner-only checks to your API.",
            },
            {
                "key": "backend-testing",
                "topic": "Automated tests & Docker",
                "kind": "optional",
                "x": 675,
                "y": 691,
                "w": 195,
                "h": 48,
                "explanation": "Optional engineering practices: write automated endpoint tests and containerize your app with Docker.",
                "prerequisites": ["authentication"],
                "resources": [
                    {"title": "Django testing overview", "url": "https://docs.djangoproject.com/en/stable/topics/testing/"},
                    {"title": "Docker getting started", "url": "https://docs.docker.com/get-started/"},
                ],
                "project": "Write unit tests covering login, permissions, and database creation.",
            },
        ],
        "edges": [
            {"from": "python-lang", "to": "language-basics", "style": "choice"},
            {"from": "js-lang", "to": "language-basics", "style": "choice"},
            {"from": "git-cli", "to": "language-basics", "style": "optional", "from_side": "right", "to_side": "left"},
            {"from": "language-basics", "to": "django-framework", "style": "choice"},
            {"from": "language-basics", "to": "node-express", "style": "choice"},
            {"from": "django-framework", "to": "databases", "style": "choice"},
            {"from": "node-express", "to": "databases", "style": "choice"},
            {"from": "databases", "to": "caching-orm", "style": "optional", "from_side": "right", "to_side": "left"},
            {"from": "databases", "to": "apis", "style": "main"},
            {"from": "apis", "to": "authentication", "style": "main"},
            {"from": "authentication", "to": "backend-testing", "style": "optional", "from_side": "right", "to_side": "left"},
        ],
        "groups": [
            {
                "title": "Step 1: Choose ONE language",
                "subtitle": "Start with either Python or JavaScript—not both at once.",
                "x": 175,
                "y": 24,
                "w": 590,
                "h": 110,
            },
            {
                "title": "Step 3: Choose ONE framework",
                "subtitle": "Match your chosen language (Django for Python, Express for Node.js).",
                "x": 175,
                "y": 290,
                "w": 590,
                "h": 110,
            },
        ],
    },
    "full-stack-web": {
        "title": "Full-Stack Web Development",
        "summary": "Combine frontend interfaces with backend APIs and databases, then deploy a complete web application.",
        "guidance": "You can study the Frontend and Backend columns in parallel or one after the other, then connect them and learn deployment.",
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "TypeScript",
            "React",
            "Python",
            "Django",
            "Node.js",
            "SQL",
            "API",
            "REST",
            "Docker",
            "Deployment",
        ],
        "canvas": {"width": 940, "height": 780},
        "nodes": [
            {
                "key": "fullstack-intro",
                "topic": "How full-stack apps connect",
                "kind": "main",
                "x": 350,
                "y": 36,
                "w": 240,
                "h": 58,
                "explanation": "Understand the request flow from browser UI to backend server, database, and back.",
                "prerequisites": [],
                "resources": [
                    {
                        "title": "MDN: Client-server overview",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Client-Server_overview",
                    },
                ],
                "project": "Sketch the client, API, and database layers for a simple internship board.",
            },
            {
                "key": "fs-frontend-core",
                "topic": "HTML, CSS & JavaScript",
                "kind": "main",
                "parallel": True,
                "parallel_note": "Frontend track",
                "x": 175,
                "y": 170,
                "w": 225,
                "h": 58,
                "explanation": "Build semantic, responsive pages and handle DOM updates and form validation in the browser.",
                "prerequisites": ["fullstack-intro"],
                "resources": [
                    {
                        "title": "MDN: Core learning modules",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core",
                    },
                ],
                "project": "Create a responsive search page for a sample catalog.",
            },
            {
                "key": "fs-frontend-ui",
                "topic": "Frontend framework (e.g. React)",
                "kind": "main",
                "parallel": True,
                "parallel_note": "Frontend track",
                "x": 175,
                "y": 292,
                "w": 225,
                "h": 58,
                "explanation": "Structure multi-view interfaces with components, state, and client-side routing (or server templates).",
                "prerequisites": ["fs-frontend-core"],
                "resources": [
                    {"title": "React: Quick start", "url": "https://react.dev/learn"},
                ],
                "project": "Build reusable list and detail components for your catalog.",
            },
            {
                "key": "fs-typescript",
                "topic": "TypeScript (optional)",
                "kind": "optional",
                "x": 20,
                "y": 297,
                "w": 130,
                "h": 48,
                "explanation": "Share typed API response shapes safely across frontend components.",
                "prerequisites": ["fs-frontend-core"],
                "resources": [
                    {"title": "TypeScript handbook", "url": "https://www.typescriptlang.org/docs/handbook/intro.html"},
                ],
                "project": "Type your API fetch responses with TypeScript interfaces.",
            },
            {
                "key": "fs-backend-core",
                "topic": "Python/Django or Node.js",
                "kind": "main",
                "parallel": True,
                "parallel_note": "Backend track",
                "x": 540,
                "y": 170,
                "w": 225,
                "h": 58,
                "explanation": "Set up your server framework, routing, authentication, and business logic.",
                "prerequisites": ["fullstack-intro"],
                "resources": [
                    {"title": "Django tutorial", "url": "https://docs.djangoproject.com/en/stable/intro/tutorial01/"},
                    {"title": "Express getting started", "url": "https://expressjs.com/en/starter/hello-world.html"},
                ],
                "project": "Create a backend service with user login and protected routes.",
            },
            {
                "key": "fs-backend-data",
                "topic": "Databases & REST APIs",
                "kind": "main",
                "parallel": True,
                "parallel_note": "Backend track",
                "x": 540,
                "y": 292,
                "w": 225,
                "h": 58,
                "explanation": "Persist records in SQL/PostgreSQL and expose clean JSON or form endpoints.",
                "prerequisites": ["fs-backend-core"],
                "resources": [
                    {"title": "Django: Models", "url": "https://docs.djangoproject.com/en/stable/topics/db/models/"},
                    {"title": "Django REST framework", "url": "https://www.django-rest-framework.org/tutorial/quickstart/"},
                ],
                "project": "Back your app with a database and JSON search endpoints.",
            },
            {
                "key": "fs-git",
                "topic": "Git & GitHub",
                "kind": "optional",
                "parallel": True,
                "x": 790,
                "y": 175,
                "w": 130,
                "h": 48,
                "explanation": "Coordinate frontend and backend changes with clean commits, branches, and README setup docs.",
                "prerequisites": [],
                "resources": [
                    {"title": "GitHub: Git handbook", "url": "https://guides.github.com/introduction/git-handbook/"},
                ],
                "project": "Tag a release version and write local setup instructions.",
            },
            {
                "key": "connect-fe-be",
                "topic": "Connect frontend & backend",
                "kind": "main",
                "x": 345,
                "y": 440,
                "w": 250,
                "h": 58,
                "explanation": "Wire UI forms and fetch calls to backend APIs, configure CORS, environment variables, and end-to-end auth flows.",
                "prerequisites": ["fs-frontend-ui", "fs-backend-data"],
                "resources": [
                    {"title": "MDN: Fetch API", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch"},
                    {"title": "MDN: CORS", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS"},
                ],
                "project": "Connect your frontend form and list views to live database endpoints.",
            },
            {
                "key": "deployment",
                "topic": "Deployment & hosting",
                "kind": "main",
                "x": 345,
                "y": 566,
                "w": 250,
                "h": 58,
                "explanation": "Configure production settings, HTTPS, static files, environment secrets, database migrations, and hosting.",
                "prerequisites": ["connect-fe-be"],
                "resources": [
                    {"title": "Django deployment checklist", "url": "https://docs.djangoproject.com/en/stable/howto/deployment/checklist/"},
                    {"title": "MDN: Deploying your app", "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Deployment"},
                ],
                "project": "Deploy your full-stack app with environment variables and production checks.",
            },
            {
                "key": "fs-docker-testing",
                "topic": "E2E testing & Docker",
                "kind": "optional",
                "x": 665,
                "y": 571,
                "w": 195,
                "h": 48,
                "explanation": "Optional production polish: automated integration tests, Docker Compose, and basic CI pipelines.",
                "prerequisites": ["deployment"],
                "resources": [
                    {"title": "Django testing", "url": "https://docs.djangoproject.com/en/stable/topics/testing/"},
                    {"title": "Docker Compose overview", "url": "https://docs.docker.com/compose/"},
                ],
                "project": "Run your app and database together in Docker Compose with automated tests.",
            },
        ],
        "edges": [
            {"from": "fullstack-intro", "to": "fs-frontend-core", "style": "parallel"},
            {"from": "fullstack-intro", "to": "fs-backend-core", "style": "parallel"},
            {"from": "fs-frontend-core", "to": "fs-frontend-ui", "style": "main"},
            {"from": "fs-frontend-ui", "to": "fs-typescript", "style": "optional", "from_side": "left", "to_side": "right"},
            {"from": "fs-backend-core", "to": "fs-backend-data", "style": "main"},
            {"from": "fs-backend-core", "to": "fs-git", "style": "optional", "from_side": "right", "to_side": "left"},
            {"from": "fs-frontend-ui", "to": "connect-fe-be", "style": "main"},
            {"from": "fs-backend-data", "to": "connect-fe-be", "style": "main"},
            {"from": "connect-fe-be", "to": "deployment", "style": "main"},
            {"from": "deployment", "to": "fs-docker-testing", "style": "optional", "from_side": "right", "to_side": "left"},
        ],
        "groups": [
            {
                "title": "Parallel tracks: Frontend + Backend",
                "subtitle": "Learn these side by side or finish one track first, then connect them below.",
                "x": 148,
                "y": 124,
                "w": 644,
                "h": 248,
            }
        ],
    },
    "mobile-apps": {
        "title": "Mobile App Development",
        "summary": "Choose native Android with Kotlin or cross-platform development with Flutter/Dart or React Native/JavaScript.",
        "guidance": "Start with mobile foundations, then pick ONE path—Android (Kotlin), Flutter (Dart), or React Native (JavaScript)—before connecting APIs and publishing.",
        "skills": [
            "Kotlin",
            "Java",
            "Android",
            "Android Studio",
            "Jetpack Compose",
            "Flutter",
            "Dart",
            "React Native",
            "Mobile",
            "JavaScript",
            "TypeScript",
        ],
        "canvas": {"width": 940, "height": 760},
        "nodes": [
            {
                "key": "mobile-foundations",
                "topic": "Mobile app foundations",
                "kind": "main",
                "x": 355,
                "y": 36,
                "w": 230,
                "h": 58,
                "explanation": "Understand mobile screen sizes, touch navigation, app lifecycle, and emulator/device testing.",
                "prerequisites": [],
                "resources": [
                    {"title": "Android: App fundamentals", "url": "https://developer.android.com/guide/components/fundamentals"},
                ],
                "project": "Sketch 3 screens (list, detail, settings) for a student study tracker app.",
            },
            {
                "key": "mobile-git",
                "topic": "Git & UI wireframing",
                "kind": "optional",
                "parallel": True,
                "x": 665,
                "y": 41,
                "w": 195,
                "h": 48,
                "explanation": "Version control your mobile projects and sketch screen flows before writing code.",
                "prerequisites": [],
                "resources": [
                    {"title": "GitHub: Git handbook", "url": "https://guides.github.com/introduction/git-handbook/"},
                ],
                "project": "Create a repository and wireframe your app's navigation flow.",
            },
            {
                "key": "android-kotlin",
                "topic": "Android with Kotlin",
                "kind": "choice",
                "choice_group": "mobile-stack",
                "choice_label": "Native Android",
                "x": 80,
                "y": 176,
                "w": 220,
                "h": 58,
                "explanation": "Official native Android path. Learn Kotlin syntax, null safety, classes, and coroutines.",
                "prerequisites": ["mobile-foundations"],
                "resources": [
                    {"title": "Kotlin: Get started", "url": "https://kotlinlang.org/docs/getting-started.html"},
                ],
                "project": "Write a Kotlin console tracker for daily study tasks.",
            },
            {
                "key": "jetpack-compose",
                "topic": "Android Studio & Compose",
                "kind": "choice",
                "choice_group": "mobile-ui",
                "choice_label": "Android UI",
                "x": 80,
                "y": 292,
                "w": 220,
                "h": 58,
                "explanation": "Run apps in Android Studio and build declarative screens with Jetpack Compose and Material 3.",
                "prerequisites": ["android-kotlin"],
                "resources": [
                    {"title": "Android: Jetpack Compose tutorial", "url": "https://developer.android.com/develop/ui/compose/tutorial"},
                ],
                "project": "Build a two-screen Android task app in Compose.",
            },
            {
                "key": "flutter-dart",
                "topic": "Flutter & Dart",
                "kind": "choice",
                "choice_group": "mobile-stack",
                "choice_label": "Cross-platform",
                "x": 360,
                "y": 176,
                "w": 220,
                "h": 58,
                "explanation": "Cross-platform UI toolkit from Google using the Dart language for Android and iOS from one codebase.",
                "prerequisites": ["mobile-foundations"],
                "resources": [
                    {"title": "Flutter: Get started", "url": "https://docs.flutter.dev/get-started"},
                    {"title": "Dart language tour", "url": "https://dart.dev/language"},
                ],
                "project": "Run the starter Flutter app on an emulator and customize its theme.",
            },
            {
                "key": "flutter-ui",
                "topic": "Widgets & navigation",
                "kind": "choice",
                "choice_group": "mobile-ui",
                "choice_label": "Flutter UI",
                "x": 360,
                "y": 292,
                "w": 220,
                "h": 58,
                "explanation": "Compose stateful/stateless widgets, responsive layouts, and multi-screen routing in Flutter.",
                "prerequisites": ["flutter-dart"],
                "resources": [
                    {"title": "Flutter: UI fundamentals", "url": "https://docs.flutter.dev/ui"},
                ],
                "project": "Build a two-screen Flutter task app with list and detail routes.",
            },
            {
                "key": "react-native-js",
                "topic": "React Native & JS",
                "kind": "choice",
                "choice_group": "mobile-stack",
                "choice_label": "Cross-platform",
                "x": 640,
                "y": 176,
                "w": 220,
                "h": 58,
                "explanation": "Build native mobile apps using JavaScript/TypeScript and React component patterns.",
                "prerequisites": ["mobile-foundations"],
                "resources": [
                    {"title": "React Native: Environment setup", "url": "https://reactnative.dev/docs/environment-setup"},
                ],
                "project": "Create an Expo / React Native starter screen with interactive state.",
            },
            {
                "key": "rn-components",
                "topic": "Components & navigation",
                "kind": "choice",
                "choice_group": "mobile-ui",
                "choice_label": "React Native UI",
                "x": 640,
                "y": 292,
                "w": 220,
                "h": 58,
                "explanation": "Use core mobile components, Flexbox layout, and React Navigation between screens.",
                "prerequisites": ["react-native-js"],
                "resources": [
                    {"title": "React Native: Core components", "url": "https://reactnative.dev/docs/components-and-apis"},
                ],
                "project": "Create a two-screen React Native task tracker.",
            },
            {
                "key": "mobile-data-apis",
                "topic": "Local data & REST APIs",
                "kind": "main",
                "x": 355,
                "y": 438,
                "w": 230,
                "h": 58,
                "explanation": "Persist user preferences locally and fetch/send JSON data from backend APIs with loading and error states.",
                "prerequisites": ["jetpack-compose", "flutter-ui", "rn-components"],
                "resources": [
                    {"title": "Android: Data storage", "url": "https://developer.android.com/training/data-storage"},
                    {"title": "Flutter: Fetch data from the internet", "url": "https://docs.flutter.dev/cookbook/networking/fetch-data"},
                    {"title": "React Native: Networking", "url": "https://reactnative.dev/docs/network"},
                ],
                "project": "Connect your app to a public JSON API and cache items locally.",
            },
            {
                "key": "mobile-testing-release",
                "topic": "Testing & app publishing",
                "kind": "main",
                "x": 355,
                "y": 556,
                "w": 230,
                "h": 58,
                "explanation": "Test layouts on real devices, debug performance, sign builds, and prepare Play Store / App Store listings.",
                "prerequisites": ["mobile-data-apis"],
                "resources": [
                    {"title": "Android: Publish your app", "url": "https://developer.android.com/studio/publish"},
                    {"title": "Flutter: Build & release", "url": "https://docs.flutter.dev/deployment/android"},
                ],
                "project": "Run widget/UI tests and generate a signed release build.",
            },
            {
                "key": "mobile-notifications",
                "topic": "Offline sync & push alerts",
                "kind": "optional",
                "x": 665,
                "y": 561,
                "w": 200,
                "h": 48,
                "explanation": "Optional advanced topics: background sync, local SQLite databases, and push notifications.",
                "prerequisites": ["mobile-data-apis"],
                "resources": [
                    {"title": "Firebase Cloud Messaging", "url": "https://firebase.google.com/docs/cloud-messaging"},
                ],
                "project": "Add a local SQLite cache or reminder notification to your app.",
            },
        ],
        "edges": [
            {"from": "mobile-foundations", "to": "mobile-git", "style": "optional", "from_side": "right", "to_side": "left"},
            {"from": "mobile-foundations", "to": "android-kotlin", "style": "choice"},
            {"from": "mobile-foundations", "to": "flutter-dart", "style": "choice"},
            {"from": "mobile-foundations", "to": "react-native-js", "style": "choice"},
            {"from": "android-kotlin", "to": "jetpack-compose", "style": "choice"},
            {"from": "flutter-dart", "to": "flutter-ui", "style": "choice"},
            {"from": "react-native-js", "to": "rn-components", "style": "choice"},
            {"from": "jetpack-compose", "to": "mobile-data-apis", "style": "main"},
            {"from": "flutter-ui", "to": "mobile-data-apis", "style": "main"},
            {"from": "rn-components", "to": "mobile-data-apis", "style": "main"},
            {"from": "mobile-data-apis", "to": "mobile-testing-release", "style": "main"},
            {"from": "mobile-testing-release", "to": "mobile-notifications", "style": "optional", "from_side": "right", "to_side": "left"},
        ],
        "groups": [
            {
                "title": "Choose ONE mobile development path",
                "subtitle": "Pick Native Android (Kotlin), Flutter (Dart), or React Native (JS)—don't learn all three at once.",
                "x": 54,
                "y": 134,
                "w": 832,
                "h": 240,
            }
        ],
    },
}

ROADMAP_CHOICES = [(key, ROADMAPS[key]["title"]) for key in ROADMAP_ORDER]

SKILL_ALIASES = {
    "html5": "html",
    "css3": "css",
    "tailwind": "tailwind css",
    "tailwindcss": "tailwind css",
    "js": "javascript",
    "ts": "typescript",
    "react.js": "react",
    "reactjs": "react",
    "vue.js": "vue",
    "vuejs": "vue",
    "node": "node.js",
    "nodejs": "node.js",
    "expressjs": "express",
    "django rest framework": "rest",
    "drf": "rest",
    "rest api": "rest",
    "rest apis": "rest",
    "mysql": "database",
    "postgresql": "database",
    "postgres": "database",
    "sqlite": "database",
    "mongodb": "database",
    "auth": "authentication",
    "jwt": "authentication",
    "oauth": "authentication",
    "github": "git",
    "full stack": "full-stack",
    "fullstack": "full-stack",
    "ci/cd": "deployment",
    "compose": "jetpack compose",
}


def _normalize_skill(skill):
    normalized = skill.strip().casefold()
    return SKILL_ALIASES.get(normalized, normalized)


def _node_by_key(roadmap):
    return {node["key"]: node for node in roadmap["nodes"]}


def calculate_roadmap_progress(roadmap, completed_keys):
    """Compute core milestone progress (1 per choice_group) and total completed topics."""
    nodes = roadmap["nodes"]
    valid_keys = {node["key"] for node in nodes}
    completed = set(completed_keys) & valid_keys

    core_units = []
    seen_groups = set()
    for node in nodes:
        group = node.get("choice_group")
        if group:
            if group not in seen_groups:
                seen_groups.add(group)
                group_keys = {n["key"] for n in nodes if n.get("choice_group") == group}
                core_units.append(bool(completed & group_keys))
        elif node["kind"] == "main":
            core_units.append(node["key"] in completed)

    core_total = len(core_units) or len(nodes)
    core_done = sum(1 for done in core_units if done)
    percent = round(100 * core_done / core_total) if core_total else 0
    optional_done = sum(
        1 for node in nodes if node["kind"] == "optional" and node["key"] in completed
    )
    return {
        "completed_keys": completed,
        "core_done": core_done,
        "core_total": core_total,
        "percent": percent,
        "total_done": len(completed),
        "total_topics": len(nodes),
        "optional_done": optional_done,
    }


def _edge_path(src, dst, from_side=None, to_side=None, lane_y=None):
    """Return an orthogonal SVG route, optionally joining a shared fork or merge lane."""
    if from_side == "right":
        start = (src["x"] + src["w"], src["y"] + src["h"] / 2)
    elif from_side == "left":
        start = (src["x"], src["y"] + src["h"] / 2)
    else:
        start = (src["x"] + src["w"] / 2, src["y"] + src["h"])

    if to_side == "left":
        end = (dst["x"], dst["y"] + dst["h"] / 2)
    elif to_side == "right":
        end = (dst["x"] + dst["w"], dst["y"] + dst["h"] / 2)
    else:
        end = (dst["x"] + dst["w"] / 2, dst["y"])

    if lane_y is not None:
        points = [start, (start[0], lane_y), (end[0], lane_y), end]
    elif from_side or to_side:
        if abs(start[1] - end[1]) < 2:
            points = [start, end]
        else:
            lane_x = (start[0] + end[0]) / 2
            points = [start, (lane_x, start[1]), (lane_x, end[1]), end]
    elif abs(start[0] - end[0]) < 2 or abs(start[1] - end[1]) < 2:
        points = [start, end]
    else:
        lane_y = (start[1] + end[1]) / 2
        points = [start, (start[0], lane_y), (end[0], lane_y), end]

    compact_points = [points[0]]
    for point in points[1:]:
        if point != compact_points[-1]:
            compact_points.append(point)
    commands = [f"M {compact_points[0][0]:.1f} {compact_points[0][1]:.1f}"]
    commands.extend(f"L {x:.1f} {y:.1f}" for x, y in compact_points[1:])
    return " ".join(commands)


def build_diagram_data(roadmap, completed_keys):
    """Build render-ready node and SVG edge structures for the visual roadmap."""
    node_map = _node_by_key(roadmap)
    progress = calculate_roadmap_progress(roadmap, completed_keys)
    completed = progress["completed_keys"]

    nodes = []
    for node in roadmap["nodes"]:
        prereq_items = [
            {
                "key": key,
                "topic": node_map[key]["topic"] if key in node_map else key,
            }
            for key in node.get("prerequisites", [])
        ]
        nodes.append(
            {
                **node,
                "completed": node["key"] in completed,
                "prereq_items": prereq_items,
            }
        )

    raw_edges = roadmap.get("edges", [])
    outgoing = {}
    incoming = {}
    for edge in raw_edges:
        if edge.get("from_side") or edge.get("to_side"):
            continue
        style = edge.get("style", "main")
        outgoing.setdefault((edge["from"], style), []).append(edge["to"])
        incoming.setdefault((edge["to"], style), []).append(edge["from"])

    edges = []
    for edge in raw_edges:
        src = node_map.get(edge["from"])
        dst = node_map.get(edge["to"])
        if not src or not dst:
            continue
        style = edge.get("style", "main")
        lane_y = None
        if not edge.get("from_side") and not edge.get("to_side"):
            targets = outgoing.get((edge["from"], style), [])
            sources = incoming.get((edge["to"], style), [])
            if len(targets) > 1:
                target_top = min(node_map[key]["y"] for key in targets)
                lane_y = (src["y"] + src["h"] + target_top) / 2
            elif len(sources) > 1:
                source_bottom = max(
                    node_map[key]["y"] + node_map[key]["h"] for key in sources
                )
                lane_y = (source_bottom + dst["y"]) / 2

        path = _edge_path(
            src,
            dst,
            from_side=edge.get("from_side"),
            to_side=edge.get("to_side"),
            lane_y=lane_y,
        )
        edges.append(
            {
                "from": edge["from"],
                "to": edge["to"],
                "style": style,
                "path": path,
                "is_optional": style == "optional"
                or src.get("kind") == "optional"
                or dst.get("kind") == "optional",
            }
        )

    return {
        "nodes": nodes,
        "edges": edges,
        "groups": roadmap.get("groups", []),
        "canvas": roadmap["canvas"],
        "progress": progress,
    }


def recommend_roadmaps(required_skills):
    required = {_normalize_skill(skill) for skill in required_skills if skill.strip()}
    if not required:
        return []

    matches = []
    for key in ROADMAP_ORDER:
        roadmap = ROADMAPS[key]
        roadmap_skills = {_normalize_skill(skill) for skill in roadmap["skills"]}
        overlap = required & roadmap_skills
        if overlap:
            matches.append(
                {
                    "key": key,
                    "title": roadmap["title"],
                    "matched_count": len(overlap),
                    "match_percent": round(100 * len(overlap) / len(required)),
                }
            )
    return sorted(matches, key=lambda item: (-item["matched_count"], item["title"]))
