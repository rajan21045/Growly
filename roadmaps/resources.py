GUIDES = [
    {
        "slug": "plan-a-learning-path",
        "title": "How to plan a learning path that you can finish",
        "category": "Learning",
        "read_time": "5 min",
        "summary": "Turn a big roadmap into a small weekly plan, choose one track, and keep momentum without burning out.",
        "sections": [
            ("Choose one outcome", "Pick a practical result you want to reach, such as shipping a small API or publishing a responsive portfolio. Use that outcome to decide which roadmap branches matter now."),
            ("Keep the main path small", "Study the core milestones first. Treat alternative frameworks and optional tools as choices, not a checklist you must complete."),
            ("Make a weekly rhythm", "Set a few short sessions each week. End each session by writing down the next action so it is easy to start again."),
            ("Build while you learn", "Use each milestone to improve one project. A working result makes gaps visible and gives you something concrete to show."),
        ],
    },
    {
        "slug": "learn-by-building",
        "title": "Learn by building: a project-first workflow",
        "category": "Projects",
        "read_time": "6 min",
        "summary": "A repeatable loop for turning a topic into a small, finished project instead of another pile of notes.",
        "sections": [
            ("Start with a tiny brief", "Write one sentence describing who the project helps and what it should do. Keep the first version small enough to finish in a few sessions."),
            ("List the unknowns", "Identify the concepts and tools you need. Learn only enough to make the next feature work, then return to the build."),
            ("Ship a useful first version", "Prioritize the main flow, clear errors, and a short README. Polish after the core experience works."),
            ("Reflect and extend", "Record what surprised you and choose one focused improvement. Add tests, accessibility, persistence, or deployment as a next step."),
        ],
    },
    {
        "slug": "strong-project-readme",
        "title": "Write a project README people can actually use",
        "category": "Portfolio",
        "read_time": "4 min",
        "summary": "Help someone understand, run, and evaluate your project with a concise README.",
        "sections": [
            ("Lead with the result", "Explain what the project does and show a screenshot or short demo near the top."),
            ("Document setup", "List prerequisites, installation, environment variables, and the exact command to run the app."),
            ("Describe decisions", "Call out important trade-offs, known limitations, and what you would improve next."),
            ("Make it verifiable", "Include test commands and a small feature checklist. Never put credentials or private data in examples."),
        ],
    },
    {
        "slug": "debug-with-browser-tools",
        "title": "Debug a web page with browser developer tools",
        "category": "Frontend",
        "read_time": "7 min",
        "summary": "Use the Elements, Console, and Network panels to move from a vague bug report to a reproducible fix.",
        "sections": [
            ("Reproduce one symptom", "Write down the action, expected result, and actual result. Keep the browser state and viewport consistent."),
            ("Inspect the rendered page", "Use Elements to check computed styles, box sizes, and accessible names before changing CSS."),
            ("Check requests and errors", "Use Network to inspect status codes and payloads, and Console to find the first relevant exception."),
            ("Verify the fix", "Repeat the exact steps and check a narrow viewport and keyboard interaction before closing the issue."),
        ],
    },
]

NEWSLETTERS = [
    {"topic": "frontend", "title": "Frontend Fieldnotes", "subtitle": "Interfaces, accessibility, browser tools, and practical UI patterns.", "cadence": "Monthly"},
    {"topic": "backend", "title": "Backend Briefing", "subtitle": "APIs, databases, reliability, security, and service design.", "cadence": "Monthly"},
    {"topic": "mobile", "title": "Mobile Build Notes", "subtitle": "Native and cross-platform app foundations, testing, and release craft.", "cadence": "Monthly"},
    {"topic": "projects", "title": "Project Practice", "subtitle": "Small build prompts, portfolio advice, and ways to show your work.", "cadence": "Monthly"},
]

CODING_PROBLEMS = [
    {
        "slug": "sum-two-integers-c", "title": "Sum Two Integers", "language": "C", "difficulty": "Easy", "topic": "Input and output",
        "summary": "Read two integers and print their sum.",
        "statement": "Read two signed integers from standard input. Print their sum followed by a newline.",
        "sample_input": "8 13", "sample_output": "21", "constraints": "The values fit in a signed 32-bit integer.",
        "starter": "#include <stdio.h>\n\nint main(void) {\n    int a, b;\n    // Read the input and print the sum.\n    return 0;\n}",
        "tags": ["C", "stdio", "beginner"],
    },
    {
        "slug": "count-vowels-c", "title": "Count the Vowels", "language": "C", "difficulty": "Easy", "topic": "Strings and loops",
        "summary": "Count vowels in a line of text without counting spaces or punctuation.",
        "statement": "Read one line and count the letters a, e, i, o, u in either case. Print the count.",
        "sample_input": "Growly learners", "sample_output": "5", "constraints": "The line contains at most 200 visible ASCII characters.",
        "starter": "#include <stdio.h>\n\nint main(void) {\n    char text[201];\n    // Read a line and count vowels.\n    return 0;\n}",
        "tags": ["C", "strings", "loops"],
    },
    {
        "slug": "reverse-array-c", "title": "Reverse an Array", "language": "C", "difficulty": "Easy", "topic": "Arrays",
        "summary": "Reverse the order of a sequence in place and print the result.",
        "statement": "Read n followed by n integers. Reverse the array in place, then print its values separated by spaces.",
        "sample_input": "5\n3 8 2 7 1", "sample_output": "1 7 2 8 3", "constraints": "1 ≤ n ≤ 1000.",
        "starter": "#include <stdio.h>\n\nint main(void) {\n    int values[1000];\n    int n;\n    // Read, reverse, and print.\n    return 0;\n}",
        "tags": ["C", "arrays", "in-place"],
    },
    {
        "slug": "second-largest-c", "title": "Find the Second Largest", "language": "C", "difficulty": "Intermediate", "topic": "Arrays and edge cases",
        "summary": "Find the second distinct largest value in a list.",
        "statement": "Read n integers and print the second largest distinct value. If there is no second distinct value, print NONE.",
        "sample_input": "6\n4 9 2 9 7 4", "sample_output": "7", "constraints": "1 ≤ n ≤ 10000; values are signed integers.",
        "starter": "#include <stdio.h>\n\nint main(void) {\n    int n;\n    // Track the largest and second-largest distinct values.\n    return 0;\n}",
        "tags": ["C", "arrays", "edge cases"],
    },
    {
        "slug": "balanced-brackets-c", "title": "Balanced Brackets", "language": "C", "difficulty": "Intermediate", "topic": "Stacks and strings",
        "summary": "Check whether round, square, and curly brackets are correctly nested.",
        "statement": "Given a string containing (), [], and {}, determine whether every opening bracket is closed in the correct order.",
        "sample_input": "{[()]}", "sample_output": "YES", "constraints": "The input string contains at most 10000 bracket characters.",
        "starter": "#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    char text[10001];\n    char stack[10001];\n    // Use a stack to check nesting.\n    return 0;\n}",
        "tags": ["C", "stack", "strings"],
    },
    {
        "slug": "fibonacci-iterative-c", "title": "Fibonacci Without Recursion", "language": "C", "difficulty": "Intermediate", "topic": "Functions and integer safety",
        "summary": "Compute a Fibonacci value iteratively and reason about overflow.",
        "statement": "Read n and print the nth Fibonacci number using an iterative approach. Define F(0)=0 and F(1)=1.",
        "sample_input": "10", "sample_output": "55", "constraints": "0 ≤ n ≤ 45.",
        "starter": "#include <stdio.h>\n\nint main(void) {\n    int n;\n    // Compute the sequence iteratively.\n    return 0;\n}",
        "tags": ["C", "loops", "integer safety"],
    },
]
