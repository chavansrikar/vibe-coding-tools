#!/usr/bin/env python3
"""Build the vibe-coding-tools GitHub repository content."""

import json
import os
import re
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CATS = OrderedDict([
    ("all-in-one", ("All-in-one prompt → app builders", "Build a complete app from a single prompt — best first stop for beginners.")),
    ("ai-editors", ("AI code editors & IDEs", "Editors with built-in AI chat and agents that work on real project files.")),
    ("cli-agents", ("Terminal / CLI AI agents", "Command-line agents that can read, write, and run code across a whole project.")),
    ("ai-chat", ("General AI chat (code with prompts)", "Zero-setup chat assistants for generating code and understanding errors.")),
    ("ui-website", ("UI, website & design generators", "Turn prompts into interfaces, websites, mockups, and visual assets.")),
    ("no-code", ("No-code & low-code app builders", "Visual builders with AI assistance — little or no hand-written code.")),
    ("automation", ("Workflow & automation builders", "Describe automations in plain language and connect your apps.")),
    ("ai-agents", ("AI-app / agent builders", "Frameworks and visual tools for building apps powered by LLMs.")),
    ("games", ("Game, 3D & creative builders", "Generate games, worlds, and game art from prompts.")),
    ("local-models", ("Local & self-hosted coding models", "Run coding models on your own machine — private and free.")),
    ("learn", ("Learn while you vibe", "Free structured resources to understand what the AI is writing.")),
])

CAT_TEMPLATES = {
    "all-in-one": {
        "install": [
            "Open the official site: {url}",
            "Create a free account (email, Google, or GitHub sign-in).",
            "Click **New project** and choose *start from a prompt / description*.",
            "Type a clear, specific description of the app you want.",
            "Preview the result, ask for changes in chat, then **Export** or **Deploy** (free subdomain usually available).",
        ],
        "pros": [
            "No local setup — everything runs in the browser.",
            "A usable app can be generated from one sentence.",
            "Visual editor plus AI chat for quick iteration.",
            "Great for prototypes, demos, and learning by example.",
        ],
        "cons": [
            "Free credits/usage are limited; free projects may be public.",
            "Generated code can be hard to move to a large production app.",
            "Backend/database features may require a paid plan.",
        ],
        "prompt": "Build a simple to-do list website with a title, an input box, an Add button, and the ability to mark tasks done. Use bright, friendly colors.",
    },
    "ai-editors": {
        "install": [
            "Download the editor for your OS from {url}.",
            "Install it and sign in with the free tier.",
            "Open a folder (or create a new project).",
            "Open the AI chat panel and describe what you want to build or change.",
            "Review the proposed edits, accept them, and run your app locally.",
        ],
        "pros": [
            "AI works directly on your real project files.",
            "Full control over the code and your tooling.",
            "Usually based on VS Code, so the learning curve is gentle.",
            "Free tier available to get started.",
        ],
        "cons": [
            "Some basic coding knowledge helps when reviewing changes.",
            "Free tiers cap the number of AI requests/chats.",
            "Large projects can consume credits quickly.",
        ],
        "prompt": "Create a Python script that reads a CSV file and prints a summary of each column. Add clear comments and a short usage example.",
    },
    "cli-agents": {
        "install": [
            "Install the prerequisites shown in the tool's official docs (Python or Node.js).",
            "Install the agent with the command in the **Install** section below.",
            "Sign in or add your API key (free-model options are listed under Limits).",
            "`cd` into your project folder.",
            "Run the agent and describe the task in plain English; review its changes before accepting.",
        ],
        "pros": [
            "Can edit many files at once, not just snippets.",
            "Works with your existing codebase and git workflow.",
            "Scriptable and automatable from the terminal.",
            "Often free when paired with an open model or free account.",
        ],
        "cons": [
            "Requires comfort with the command line.",
            "API usage can cost money if no free model is used.",
            "Always review changes before committing.",
        ],
        "prompt": "Add a /health endpoint to this FastAPI app that returns {'status': 'ok'}, plus a test for it.",
    },
    "ai-chat": {
        "install": [
            "Open {url} in your browser.",
            "Create a free account (or continue as a guest where allowed).",
            "Paste a clear, specific prompt describing what you need.",
            "Copy the generated code into a file in your project.",
            "Ask follow-up questions to fix errors or add features.",
        ],
        "pros": [
            "No installation or configuration required.",
            "Excellent for explanations and debugging.",
            "Free tiers are generous for beginners.",
            "Available on any device with a browser.",
        ],
        "cons": [
            "You must copy/paste code manually.",
            "No direct access to your project files unless connected.",
            "Free models may be less capable than paid ones.",
        ],
        "prompt": "Explain this error in simple terms and show me the corrected code: [paste your error and code here]",
    },
    "ui-website": {
        "install": [
            "Open {url} and create a free account.",
            "Start a new project and choose *generate from prompt* or a blank canvas.",
            "Describe the screen, page, or component you want.",
            "Customize the generated result in the visual editor.",
            "Export the code or publish on a free subdomain.",
        ],
        "pros": [
            "Produces polished, good-looking output very quickly.",
            "Often exports clean HTML/CSS/React code.",
            "Visual editing makes it easy for non-coders to tweak results.",
            "Free tiers are usually enough for personal projects.",
        ],
        "cons": [
            "Mostly front-end focused — limited backend logic.",
            "Free plans may add watermarks or limit exports.",
            "Generated layouts can look generic without refinement.",
        ],
        "prompt": "Design a landing page for a plant shop with a hero image area, three feature cards, a newsletter signup, and a footer. Use a calm green color palette.",
    },
    "no-code": {
        "install": [
            "Sign up for a free plan at {url}.",
            "Create a new app from scratch or a template.",
            "Connect a data source (spreadsheet, database, or built-in tables).",
            "Use the AI assistant to generate screens, fields, and logic.",
            "Test and publish your app.",
        ],
        "pros": [
            "Little or no hand-written code needed.",
            "Visual editors are approachable for beginners.",
            "Great for internal tools, portals, and data-driven apps.",
            "Free plans exist for small projects.",
        ],
        "cons": [
            "Platform lock-in — exporting elsewhere can be difficult.",
            "Free plans limit records, users, or number of apps.",
            "Complex custom logic may require a paid tier.",
        ],
        "prompt": "Create a simple membership directory with a list view, a search box, and a form to add new members with name, email, and join date.",
    },
    "automation": {
        "install": [
            "Sign up at {url} or self-host using the free open-source edition.",
            "Create a new workflow/automation.",
            "Choose a trigger (e.g. new email, form submission, schedule).",
            "Add actions using the visual builder or describe them in chat.",
            "Test with sample data, then turn the workflow on.",
        ],
        "pros": [
            "Connects dozens or hundreds of apps without code.",
            "Saves repetitive manual work.",
            "Open-source options can be run completely free.",
            "AI helpers can generate workflows from a description.",
        ],
        "cons": [
            "Free plans cap runs/tasks per month.",
            "Debugging failures can be confusing for newcomers.",
            "Complex workflows need careful design.",
        ],
        "prompt": "When a new row is added to my Google Sheet, send me a Slack message with the row contents and save a copy to a text file.",
    },
    "ai-agents": {
        "install": [
            "Use the hosted free tier at {url}, or self-host with Docker for full control.",
            "Create a new app/agent project.",
            "Choose a model (a free model or your own API key).",
            "Add instructions, a system prompt, and any documents/data.",
            "Test in the chat playground, then publish or embed.",
        ],
        "pros": [
            "Build real AI-powered apps and chatbots visually.",
            "Many options are open source and free to self-host.",
            "Support for documents, tools, and plugins.",
            "Fast path from idea to working agent.",
        ],
        "cons": [
            "You usually need an API key or model subscription for full power.",
            "Free cloud quotas are limited.",
            "Self-hosting requires some technical comfort.",
        ],
        "prompt": "Create a customer-support assistant that answers questions using only the help documents I upload, and escalates to email when it does not know the answer.",
    },
    "games": {
        "install": [
            "Open or download the tool from {url}.",
            "Create a new game/project.",
            "Describe your game idea, style, and mechanics in the prompt box.",
            "Generate characters, levels, or code, then assemble them in the editor.",
            "Preview and export or publish your game.",
        ],
        "pros": [
            "Very fast way to prototype game ideas.",
            "AI art generation helps non-artists.",
            "Browser-based options need no installation.",
            "Free credits are usually available to start.",
        ],
        "cons": [
            "Generated games are usually simple prototypes.",
            "Free credits limit how much art/content you can make.",
            "Commercial use may require a paid plan.",
        ],
        "prompt": "Make a simple 2D platformer where a character collects coins and avoids spikes. Use a colorful cartoon style and add a score counter.",
    },
    "local-models": {
        "install": [
            "Install the runtime using the command in the **Install** section below.",
            "Download/open a coding model (a small model like qwen2.5-coder is a good start).",
            "Run the model locally or connect it to your editor/agent.",
            "Ask it to generate or explain code — no account or API key needed.",
        ],
        "pros": [
            "Completely free after hardware cost.",
            "Private — your code never leaves your machine.",
            "Works offline once the model is downloaded.",
            "No rate limits or API bills.",
        ],
        "cons": [
            "Needs a reasonably powerful computer (RAM/GPU).",
            "Smaller local models are weaker than top cloud models.",
            "Setup takes more effort than a browser tool.",
        ],
        "prompt": "Write a Python function that validates an email address and explain each line. Keep it beginner-friendly.",
    },
    "learn": {
        "install": [
            "Open {url} in your browser.",
            "Create a free account if the site offers progress tracking.",
            "Start with the beginner/first lesson.",
            "Practice by building a very small project of your own.",
            "Keep an AI chat open to explain anything you do not understand.",
        ],
        "pros": [
            "Completely free, high-quality learning material.",
            "Structured path from beginner to advanced.",
            "Builds real understanding of what AI tools generate.",
            "No installation needed for most.",
        ],
        "cons": [
            "Slower than instant AI generation.",
            "Requires consistent practice to see progress.",
            "Less exciting than seeing a full app appear immediately.",
        ],
        "prompt": "I just finished the first lesson. Explain the concept of a variable like I am 10 years old, then give me one tiny practice exercise.",
    },
}

TOOLS = []


def tool(name, cat, desc, url, status, limits, best="", pricing="", slug=None, **extra):
    d = {
        "name": name,
        "slug": slug or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"),
        "category": cat,
        "description": desc,
        "url": url,
        "pricing": pricing or (url.rstrip("/") + "/pricing"),
        "free_status": status,
        "limits": limits,
        "best_for": best,
    }
    d.update(extra)
    TOOLS.append(d)


# 1. All-in-one -------------------------------------------------------------
tool("Lovable", "all-in-one", "Describe an app in plain English and get a full working web app with a visual editor. The most beginner-friendly prompt-to-app tool.", "https://lovable.dev", "Free credits", "Free credits on signup; free projects may be public. Paid plans add private projects and more credits.", "Your first app from one sentence")
tool("Bolt.new", "all-in-one", "Prompt → a complete full-stack app running instantly in the browser, with no local setup.", "https://bolt.new", "Free credits", "Daily free tokens; free workspaces are public. More tokens with paid plans.", "Instant full-stack prototypes")
tool("Replit Agent", "all-in-one", "Cloud IDE where an AI agent builds, runs, and deploys apps from a plain-language prompt.", "https://replit.com", "Free tier", "Free plan includes limited agent credits; always-on deployments and more compute require paid.", "Build and host in one place")
tool("Emergent", "all-in-one", "Prompt-based full-stack app builder with one-click deployment.", "https://emergent.sh", "Free credits", "Free credits at signup; deployment limits on the free tier.", "Prompt-to-deploy experiments")
tool("Lovable Spark", "all-in-one", "A lightweight prompt playground from Lovable for trying quick app ideas.", "https://lovable.dev", "Free / varies", "Access and limits vary; check the official site.", "Quick idea sketches")
tool("Softgen", "all-in-one", "Turn an idea into a full-stack app with database and authentication included.", "https://softgen.ai", "Free trial credits", "Free trial credits; ongoing use requires a paid plan.", "Apps needing login + data")
tool("Dyad", "all-in-one", "Open-source, local Lovable-style app builder that runs on your own machine.", "https://dyad.sh", "Open source", "Free software; you bring your own model API key (free model options exist).", "Privacy-focused local building")
tool("Lyzr Studio", "all-in-one", "Build AI agents and simple apps from prompts with a visual studio.", "https://lyzr.ai", "Free credits", "Free credits at signup; heavier usage requires paid plans.", "AI agent prototypes")
tool("Codiga", "all-in-one", "Code snippet library with AI-assisted generation and reuse.", "https://codiga.io", "Free tier", "Free tier for individuals; team features are paid.", "Reusable code snippets")
tool("AppFlowy AI", "all-in-one", "Open-source workspace/notion alternative with optional AI features.", "https://appflowy.io", "Open source", "Free self-hosted version; AI features may need your own key.", "Docs + AI in one place")
tool("StackBlitz", "all-in-one", "Browser-based full-stack development environment; the engine behind Bolt.new.", "https://stackblitz.com", "Free tier", "Free public projects; private projects and extra compute are paid.", "Browser coding environment")
tool("CodeSandbox", "all-in-one", "Online IDE to build, run, and share web projects instantly.", "https://codesandbox.io", "Free tier", "Free public sandboxes; private templates and more resources are paid.", "Shareable coding sandboxes")
tool("Glide", "all-in-one", "Turn a spreadsheet into a web or mobile app with AI assistance.", "https://www.glideapps.com", "Free tier", "Free plan has limits on apps, rows, and users.", "Spreadsheet-to-app")
tool("Softr", "all-in-one", "Build portals, directories, and apps from Airtable data using prompts and templates.", "https://www.softr.io", "Free tier", "Free plan limits number of apps and records.", "Client portals and directories")
tool("Draftbit", "all-in-one", "Visual mobile app builder with AI assistance and React Native export.", "https://draftbit.com", "Free trial", "Free trial; publishing requires a paid plan.", "Cross-platform mobile apps")
tool("Adalo", "all-in-one", "No-code mobile and web app builder with AI features.", "https://www.adalo.com", "Free tier", "Free plan limits published apps and database records.", "Simple mobile apps")
tool("Thunkable", "all-in-one", "Drag-and-drop mobile app builder with AI assistance.", "https://thunkable.com", "Free tier", "Free tier limits projects and builds.", "Learning mobile app logic")
tool("AppInventor (MIT)", "all-in-one", "Free visual block-based Android app builder from MIT — ideal for absolute beginners.", "https://appinventor.mit.edu", "Free", "Completely free for educational and personal use.", "Kids and first-time builders")
tool("SAP Build Apps (AppGyver)", "all-in-one", "Enterprise-grade no-code app builder with a free starter tier.", "https://build.sap.com", "Free starter", "Free starter tier; advanced enterprise features require paid plans.", "Business no-code apps")
tool(
    "ArtiGram",
    "all-in-one",
    "Community for publishing, running and remixing single-page artifacts made with Claude, ChatGPT and other AI assistants.",
    "https://artigram.cafeboon.com",
    "Free",
    "Free to browse, run and remix posts without an account. Posting needs a free account (Google or Microsoft sign-in). Posts are single-page HTML, React, SVG, Markdown or Mermaid artifacts up to 16 MB, sandboxed on a separate domain; no backend hosting.",
    "Sharing a vibe-coded page with a link",
    pricing="https://artigram.cafeboon.com/about",
    affiliation="Submitted by SebastiaanBoon via issue #1, who disclosed they built ArtiGram.",
    pros=[
        "Browse, run and remix artifacts in the browser — no downloads or account needed to try them.",
        "Publish single-page HTML, React, SVG, Markdown or Mermaid artifacts up to 16 MB.",
        "Post from Claude or ChatGPT via the MCP connector, or paste code / upload a file.",
        "Updating a post keeps the same link, votes and comments; remixes link back to the original.",
        "Artifacts run in an isolated sandbox on a separate domain, and posts/comments can be reported.",
    ],
    cons=[
        "It is a sharing community, not a builder — you create the artifact in your AI assistant or editor first.",
        "Single-page only: no backend, database or server-side code.",
        "Posting requires a free account with Google or Microsoft sign-in.",
        "Public, user-generated feed; run untrusted artifacts at your own judgement.",
    ],
    install_override=[
        "Create a single-page artifact with Claude, ChatGPT or another assistant.",
        "Open https://artigram.cafeboon.com and browse the feed — trying posts needs no account.",
        "To post, sign in with Google or Microsoft and pick a community such as a/tools or a/games.",
        "Paste the code, upload a file, or connect Claude/ChatGPT through the MCP connector at /connect.",
        "Share the public link; later updates keep the same link and remixes link back to your post.",
    ],
    prompt="Build a single-page flashcard app for learning JavaScript basics. Keep everything in one self-contained HTML file so I can post it on ArtiGram.",
)

# 2. AI editors -------------------------------------------------------------
tool("Cursor", "ai-editors", "AI-first VS Code-style editor with chat, inline edits, and agents that work across your codebase.", "https://www.cursor.com", "Free tier", "Free tier includes a limited number of fast requests; Pro unlocks more.", "Learning to code with AI help")
tool("Windsurf", "ai-editors", "AI editor with a multi-file 'Cascade' agent that can build features end to end.", "https://windsurf.com", "Free tier", "Free tier with limited credits; paid plans increase usage.", "Multi-file AI editing")
tool("Trae", "ai-editors", "ByteDance's free AI IDE with a Builder mode that turns prompts into whole apps.", "https://www.trae.ai", "Free", "Generous free access with usage limits; check current quota in-app.", "Free Cursor alternative")
tool("GitHub Copilot", "ai-editors", "Inline code suggestions plus chat inside VS Code, Visual Studio, and JetBrains IDEs.", "https://github.com/features/copilot", "Free tier", "Free tier gives a limited number of completions and chats per month.", "Inline suggestions while typing")
tool("GitHub Copilot Workspace", "ai-editors", "Agentic workflow: describe an issue and get a plan plus a pull request.", "https://github.com/features/copilot", "Limited / paid", "Limited free access; generally requires Copilot or a paid plan.", "Turning issues into pull requests")
tool("Gemini Code Assist", "ai-editors", "Google's free AI coding assistant for VS Code and JetBrains.", "https://developers.google.com/gemini-code-assist", "Free tier", "Generous free tier for individuals with monthly request caps.", "Google-based AI coding help")
tool("CodeGeeX", "ai-editors", "Free AI coding assistant with VS Code and JetBrains extensions.", "https://codegeex.com", "Free", "Free to use with registration; check current quota.", "Free completion and chat")
tool("Tabnine", "ai-editors", "AI code completion tool with a free basic plan.", "https://www.tabnine.com", "Free tier", "Free basic plan; Pro adds more models and longer context.", "Simple code completion")
tool("Amazon Q Developer", "ai-editors", "AWS AI assistant for code suggestions, chat, and transformations inside IDEs.", "https://aws.amazon.com/q/developer", "Free tier", "Free tier includes a limited number of chats and transforms per month.", "AWS-related development")
tool("Sourcegraph Cody", "ai-editors", "AI coding assistant grounded in your whole codebase for accurate answers.", "https://sourcegraph.com/cody", "Free tier", "Free tier with limited chat and completions.", "Understanding large codebases")
tool("Tabby", "ai-editors", "Open-source, self-hosted AI coding assistant.", "https://tabby.tabbyml.com", "Open source", "Free self-hosted community edition; enterprise features are paid.", "Private, self-hosted completion")
tool("Codeium", "ai-editors", "Free AI code completion and chat, now part of Windsurf.", "https://codeium.com", "Free tier", "Free tier for individuals; check current plan details.", "Free editor assistant")
tool("Continue.dev", "ai-editors", "Open-source AI code assistant extension that lets you bring any model.", "https://continue.dev", "Open source", "Free open-source extension; model/API costs may apply.", "Bring-your-own-model coding")
tool("CodeBuddy", "ai-editors", "Tencent's AI coding assistant with prompt-to-app features.", "https://www.codebuddy.ai", "Free tier", "Free tier available; limits vary by region and plan.", "Chinese-language AI coding")
tool("Comate", "ai-editors", "Baidu's AI coding assistant for IDEs.", "https://comate.baidu.com", "Free tier", "Free tier for individuals; advanced features paid.", "IDE assistance in Chinese")
tool("Lingma", "ai-editors", "Alibaba's AI coding assistant with prompt-driven generation.", "https://lingma.aliyun.com", "Free tier", "Free tier available with usage limits.", "Alibaba ecosystem development")
tool("MarsCode / Doubao", "ai-editors", "ByteDance AI coding tools with completion and chat.", "https://www.marscode.com", "Free tier", "Free access with limits; check official site.", "Free AI IDE features")
tool("CodeFuse", "ai-editors", "Ant Group's AI coding assistant with an open-source model.", "https://codefuse.ai", "Open source", "Open-source model available for free use.", "Research / self-hosted coding")

# 3. CLI agents -------------------------------------------------------------
tool("Claude Code", "cli-agents", "Agentic terminal tool that can read, edit, and run code across an entire project from a task description.", "https://claude.ai/code", "Paid", "Requires a Claude Pro/Max plan or API billing — listed for reference, not free.", "Serious agentic coding", install_override=[
    "Install Node.js 18+ if not already present.",
    "Run `npm install -g @anthropic-ai/claude-code`",
    "`cd` into your project folder.",
    "Run `claude` and sign in with your paid Claude account.",
    "Describe a task in plain English and review each change before accepting.",
])
tool("OpenAI Codex CLI", "cli-agents", "Open-source terminal coding agent from OpenAI.", "https://github.com/openai/codex", "Paid (API)", "Requires an OpenAI API key / paid plan — reference only.", "OpenAI-powered CLI coding", install_override=[
    "Install Node.js 22+ or Rust, depending on install method.",
    "Run `npm install -g @openai/codex`",
    "Set your `OPENAI_API_KEY` environment variable.",
    "`cd` into your project and run `codex`.",
    "Describe your task and review the proposed changes.",
])
tool("Gemini CLI", "cli-agents", "Google's free open-source terminal AI agent with generous free access.", "https://github.com/google-gemini/gemini-cli", "Free tier", "Free with a Google account and daily request limits; paid plans raise limits.", "Free terminal agent", install_override=[
    "Install Node.js 18+.",
    "Run `npm install -g @google/gemini-cli`",
    "Run `gemini` and sign in with your Google account (free).",
    "Open a project folder and describe what you want to build or change.",
])
tool("Qwen Code", "cli-agents", "Open-source terminal coding agent from Alibaba, based on Qwen models.", "https://github.com/QwenLM/qwen-code", "Free tier", "Free with model quota limits; bring-your-own-key options available.", "Free open agent", install_override=[
    "Install Node.js 18+.",
    "Run `npm install -g @qwen-code/qwen-code`",
    "Authenticate using the free Qwen model service or your own key.",
    "`cd` into your project and run `qwen`.",
])
tool("Cline", "cli-agents", "Open-source VS Code agent that creates/edits files, runs commands, and can use free models.", "https://github.com/cline/cline", "Open source", "Free extension; model/API usage may cost — free model providers supported.", "Agent inside VS Code", install_override=[
    "Open VS Code and go to Extensions (Ctrl+Shift+X).",
    "Search for **Cline** and install it.",
    "Open Cline and choose a model provider (including free options).",
    "Open a project folder, describe your task, and approve each step.",
])
tool("Roo Code", "cli-agents", "Open-source fork of Cline with customizable agent modes.", "https://roocode.com", "Open source", "Free extension; model/API costs depend on your provider.", "Customizable coding modes", install_override=[
    "In VS Code, open Extensions and install **Roo Code**.",
    "Choose a model provider (free options available).",
    "Select a mode (Code, Architect, Ask) and describe your task.",
    "Review file edits and terminal commands before approving.",
])
tool("Kilo Code", "cli-agents", "Open-source VS Code coding agent with free-model support.", "https://kilo.ai", "Open source", "Free tier with free models; paid plans add more usage.", "Lightweight VS Code agent", install_override=[
    "Install the **Kilo Code** extension from the VS Code marketplace.",
    "Sign in or connect a free model provider.",
    "Open a project folder and describe what you need.",
])
tool("Goose", "cli-agents", "Open-source general AI agent by Block that works in the terminal and IDEs.", "https://block.github.io/goose", "Open source", "Free software; bring your own model key (free providers supported).", "General-purpose local agent", install_override=[
    "Download the installer for your OS from the official site.",
    "Run the installer and start Goose in your terminal with `goose`.",
    "Configure a model provider (local or free tier).",
    "Describe a task and let it use tools on your project.",
])
tool("OpenHands", "cli-agents", "Open-source AI software engineer that can modify repos and run code.", "https://github.com/All-Hands-AI/OpenHands", "Open source", "Free self-hosted; cloud free tier has limited usage.", "Automated software tasks", install_override=[
    "Install Docker and Docker Compose.",
    "Clone the repo: `git clone https://github.com/All-Hands-AI/OpenHands.git`",
    "`cd OpenHands && docker compose up`",
    "Open the local web UI, add a model key, and describe your task.",
])
tool("Sweep AI", "cli-agents", "AI agent that converts GitHub issue descriptions into code changes.", "https://sweep.dev", "Free tier", "Free tier for open-source / limited usage; paid plans for private repos.", "Issue-to-PR automation", install_override=[
    "Install the Sweep GitHub App from the GitHub Marketplace.",
    "Grant access to a repository.",
    "Open an issue describing the change you want.",
    "Sweep proposes a pull request — review before merging.",
])
tool("Factory AI (Droids)", "cli-agents", "AI coding agents ('Droids') for terminal and IDE workflows.", "https://factory.ai", "Paid", "Primarily paid — listed for reference only.", "Professional agent workflows", install_override=[
    "Sign up on the official site and download the Droid CLI.",
    "Authenticate with your Factory account.",
    "`cd` into your project and run `droid`.",
    "Describe your task in plain English.",
])
tool("Devika", "cli-agents", "Open-source AI software engineer you can run locally.", "https://github.com/stitionai/devika", "Open source", "Completely free and open source; bring your own model/API key.", "Local experimentation", install_override=[
    "Clone the repo: `git clone https://github.com/stitionai/devika.git`",
    "`cd devika && pip install -r requirements.txt`",
    "Configure a model in the settings UI.",
    "Run the app and describe the software you want it to build.",
])
tool("Aider", "cli-agents", "Open-source terminal pair programmer: describe changes and it edits your code files directly with git commits.", "https://aider.chat", "Open source", "Free software; works with free models or your own API key.", "Git-friendly AI pair programming", install_override=[
    "Install Python 3.9+.",
    "Run `python -m pip install aider-chat`",
    "`cd` into a git repository.",
    "Run `aider --model <your-model>` (see docs for free model options).",
    "Describe a change; Aider edits files and commits them.",
])
tool("ShellGPT", "cli-agents", "Open-source CLI tool that generates shell commands and code from natural-language prompts.", "https://github.com/mobilenextweb/shell_gpt", "Open source", "Free software; model API usage may apply (local models supported).", "Command-line helpers", install_override=[
    "Run `pip install shell-gpt`",
    "Set up your model provider or a local endpoint.",
    "Ask things like: `sgpt \"list all files larger than 100MB\"`",
    "Review the suggested command before pressing Enter.",
])

# 4. AI chat ----------------------------------------------------------------
tool("ChatGPT", "ai-chat", "General AI chatbot that writes code, explains errors, and walks beginners through problems.", "https://chatgpt.com", "Free tier", "Free tier has message/model limits; paid Plus unlocks more capable models.", "Learning and debugging")
tool("Claude", "ai-chat", "AI assistant known for careful explanations and strong reasoning about code.", "https://claude.ai", "Free tier", "Free tier has daily message limits; paid plans increase usage.", "Understanding complex code")
tool("Gemini", "ai-chat", "Google's multimodal AI chat with quick code generation.", "https://gemini.google.com", "Free tier", "Free tier available with limits; Advanced is paid.", "Quick code questions")
tool("DeepSeek", "ai-chat", "Free chat with strong coding performance, especially for generating and refactoring code.", "https://chat.deepseek.com", "Free", "Free chat with reasonable usage limits; API is separately billed.", "Generating code for free")
tool("Meta AI", "ai-chat", "Meta's free assistant for simple code generation and answers.", "https://www.meta.ai", "Free", "Free to use; advanced features may require login.", "Simple scripts")
tool("Le Chat", "ai-chat", "Mistral's AI chat with code generation capabilities.", "https://chat.mistral.ai", "Free tier", "Free tier with usage limits; paid plans for heavier use.", "European model option")
tool("Perplexity", "ai-chat", "AI search engine that finds code snippets with sources and citations.", "https://www.perplexity.ai", "Free tier", "Free tier has limited Pro searches per day.", "Researching code with sources")
tool("Microsoft Copilot", "ai-chat", "Free AI chat integrated with Windows, Edge, and Microsoft 365.", "https://copilot.microsoft.com", "Free tier", "Free tier available; paid Copilot Pro adds more features.", "Windows users")
tool("You.com", "ai-chat", "AI chat combined with web search and code generation.", "https://you.com", "Free tier", "Free tier with limits; paid plans available.", "Search + code")
tool("Poe", "ai-chat", "Access many different AI bots from one interface.", "https://poe.com", "Free tier", "Free daily points; heavy usage requires subscription.", "Trying multiple AIs")
tool("HuggingFace Chat", "ai-chat", "Chat with a wide range of open models hosted on Hugging Face.", "https://huggingface.co/chat", "Free tier", "Free with rate limits; Pro unlocks more models and speed.", "Experimenting with open models")
tool("Phind", "ai-chat", "Developer-focused AI search and chat for technical questions.", "https://www.phind.com", "Free tier", "Free tier with limited queries; Pro gives more.", "Developer Q&A")

# 5. UI / website -----------------------------------------------------------
tool("v0", "ui-website", "Vercel's UI generator: describe a screen and get clean React + Tailwind code.", "https://v0.dev", "Free tier", "Free tier has limited generations/credits; paid plans add more.", "Generating React components")
tool("Framer AI", "ui-website", "Generate a designed website from a prompt and edit it visually.", "https://www.framer.com/ai", "Free tier", "Free tier can publish with a Framer subdomain; custom domains/paid features cost extra.", "Beautiful marketing sites")
tool("Uizard", "ui-website", "Describe an app screen and get an editable mockup/design.", "https://uizard.io", "Free tier", "Free plan limits projects and exports; paid plans unlock more.", "App mockups without design skills")
tool("Anima", "ui-website", "Convert prompts or Figma designs into React/HTML code.", "https://www.animaapp.com", "Free tier", "Free tier has limited exports; paid plans for full code access.", "Figma-to-code")
tool("TeleportHQ", "ui-website", "Turn prompts or designs into clean front-end code.", "https://teleporthq.io", "Free tier", "Free plan available; paid plans add private projects and exports.", "Front-end code generation")
tool("Galileo AI", "ui-website", "Text → high-fidelity UI designs for web and mobile.", "https://www.galileo.ai", "Free / varies", "Access and free limits vary; check the official site.", "High-fidelity UI concepts")
tool("Banani", "ui-website", "Prompt → website mockups and screens instantly.", "https://banani.co", "Free tier", "Free tier with limited generations; paid plans for more.", "Fast visual mockups")
tool("Pinegrow AI", "ui-website", "Visual website builder with AI-assisted page generation.", "https://pinegrow.com", "Free trial", "Free trial; a license is needed to keep using it.", "Visual HTML/CSS editing")
tool("Relume", "ui-website", "Prompt → AI sitemap and wireframes for Webflow and Figma.", "https://www.relume.io", "Free tier", "Free tier has limited generations; paid plans unlock full library.", "Webflow site planning")
tool("Wix AI Website Builder", "ui-website", "Answer a few prompts and get a complete website with AI-written content.", "https://www.wix.com/ai", "Free tier", "Free plan shows Wix ads and uses a Wix subdomain.", "Small business websites")
tool("Squarespace AI", "ui-website", "AI-assisted website building and content tools.", "https://www.squarespace.com", "Free trial", "Free trial only; publishing requires a paid plan.", "Portfolios and shops")
tool("Webflow AI", "ui-website", "Generate site sections, copy, and images inside Webflow.", "https://webflow.com/ai", "Free tier", "Free starter plan for learning; publishing needs a paid site plan.", "Designer-friendly sites")
tool("10Web AI Builder", "ui-website", "AI website builder that generates WordPress sites.", "https://10web.io", "Free trial", "Free trial; hosting plans are paid.", "WordPress sites")
tool("Hostinger AI Builder", "ui-website", "Prompt-based website creation tied to Hostinger hosting.", "https://www.hostinger.com/website-builder", "Paid bundle", "Builder is bundled with hosting; check for free trial.", "Hosting + site together")
tool("Duda AI", "ui-website", "AI content and site-building assistance within Duda.", "https://www.duda.co", "Free trial", "Free trial; publishing requires a paid plan.", "Agency website builds")
tool("Zyro", "ui-website", "Simple AI website builder with a free plan.", "https://zyro.com", "Free tier", "Free plan with Zyro branding; paid plans remove it.", "Very simple sites")
tool("Jimdo AI", "ui-website", "AI-assisted website builder for small sites and shops.", "https://www.jimdo.com", "Free tier", "Free plan with ads/Jimdo subdomain; paid plans unlock more.", "Personal sites")
tool("Canva Magic Studio", "ui-website", "AI design suite for graphics, presentations, and social content.", "https://www.canva.com/magic", "Free tier", "Generous free tier; Pro unlocks more AI credits and assets.", "App visuals and marketing")
tool("Adobe Firefly", "ui-website", " generative AI for images and design assets inside Adobe apps.", "https://www.adobe.com/firefly", "Free credits", "Free monthly generative credits; more with Creative Cloud.", "Quality image assets")
tool("Figma AI", "ui-website", "AI features for UI design, content generation, and brainstorming.", "https://www.figma.com/ai", "Free tier", "Free tier includes limited AI credits; paid plans add more.", "Designers using Figma")
tool("Whimsical AI", "ui-website", "AI-assisted flowcharts, wireframes, and mind maps.", "https://whimsical.com", "Free tier", "Free plan with limited AI generations.", "Flowcharts and wireframes")
tool("Miro AI", "ui-website", "AI features for whiteboards, diagrams, and sticky notes.", "https://miro.com/ai", "Free tier", "Free plan has limited AI credits.", "Brainstorming visually")
tool("Mural AI", "ui-website", "AI-assisted brainstorming and diagramming for teams.", "https://www.mural.co", "Free tier", "Free tier with limited AI usage.", "Team workshops")
tool("Spline AI", "ui-website", "Prompt/design → 3D scenes and models in the browser.", "https://spline.design", "Free tier", "Free tier with limited AI generations; paid plans for more.", "3D web scenes")
tool("Leonardo AI", "ui-website", "AI image generation for game and app assets.", "https://leonardo.ai", "Free credits", "Daily free token allowance; paid plans add more.", "Stylized app/game art")
tool("Ideogram", "ui-website", "AI image generator especially good at text inside images.", "https://ideogram.ai", "Free tier", "Free tier with daily credits; paid plans for more and commercial use.", "Images with readable text")
tool("Recraft", "ui-website", "AI vector and image generation for design assets and icons.", "https://www.recraft.ai", "Free tier", "Free tier with limited generations; paid plans unlock more.", "Icons and vectors")

# 6. No-code ----------------------------------------------------------------
tool("Bubble", "no-code", "Visual no-code web app builder with AI features and plugins.", "https://bubble.io", "Free tier", "Free plan for learning/prototyping; publishing and capacity are paid.", "Full no-code web apps")
tool("FlutterFlow", "no-code", "Prompt/design → Flutter mobile app code with a visual editor.", "https://www.flutterflow.io", "Free tier", "Free plan for learning; exporting code and publishing require paid.", "Cross-platform apps")
tool("AppSheet", "no-code", "Google's no-code app builder from spreadsheets and databases.", "https://www.appsheet.com", "Free tier", "Free tier for basic use with limits on users and features.", "Internal data apps")
tool("Airtable AI", "no-code", "Database/app builder with AI fields and automation.", "https://www.airtable.com/ai", "Free tier", "Free plan has record/base limits; AI usage may be metered.", "Data-driven apps")
tool("Baserow AI", "no-code", "Open-source Airtable alternative with AI features.", "https://baserow.io", "Open source", "Free self-hosted edition; hosted plans have usage limits.", "Private no-code database")
tool("Notion AI", "no-code", "AI inside Notion for writing, summaries, and simple databases.", "https://www.notion.com/product/ai", "Free trial", "Limited free trial; AI add-on is paid afterwards.", "Docs and lightweight apps")
tool("Coda AI", "no-code", "Docs that work like apps, with AI assistance.", "https://coda.io", "Free tier", "Free tier includes limited AI credits; paid plans add more.", "Doc-app hybrids")
tool("ClickUp AI / Brain", "no-code", "AI for tasks, docs, and lightweight apps inside ClickUp.", "https://clickup.com/ai", "Free tier", "Free plan has limited AI usage; paid Brain add-on unlocks more.", "Project management + AI")
tool("Monday.com AI", "no-code", "Work OS with AI blocks and app-building features.", "https://monday.com", "Free tier", "Free plan for up to a few seats; AI credits are limited.", "Team workflow apps")
tool("NocoDB", "no-code", "Open-source Airtable alternative that turns databases into spreadsheets.", "https://www.nocodb.com", "Open source", "Free and open source, including self-hosting.", "Self-hosted database UI")
tool("Appsmith", "no-code", "Open-source platform for building internal tools with AI assistance.", "https://www.appsmith.com", "Open source", "Free community edition; cloud and enterprise features are paid.", "Internal dashboards")
tool("Retool", "no-code", "Build internal tools and admin panels with AI help.", "https://retool.com", "Free tier", "Free tier for small teams; advanced features and users are paid.", "Internal tools")
tool("ToolJet", "no-code", "Open-source low-code builder with AI-assisted app creation.", "https://www.tooljet.com", "Open source", "Free open-source edition; paid cloud plans for more.", "Dashboards and tools")
tool("Budibase", "no-code", "Open-source low-code platform for internal apps.", "https://budibase.com", "Open source", "Free self-hosted edition; cloud plans are paid.", "Self-hosted internal tools")
tool("Lowcoder", "no-code", "Open-source low-code app builder with AI features.", "https://www.lowcoder.cloud", "Open source", "Free open-source community edition.", "Open-source app building")
tool("Rows", "no-code", "Spreadsheet that can build simple AI-powered apps and automations.", "https://rows.com", "Free tier", "Free tier with limits; paid plans add more AI and rows.", "Spreadsheet apps")
tool("Smartsheet", "no-code", "Work management platform with AI-assisted app building.", "https://www.smartsheet.com", "Free trial", "Free trial; full use requires a paid plan.", "Enterprise work apps")
tool("SmartSuite", "no-code", "No-code work management with AI features.", "https://www.smartsuite.com", "Free tier", "Free plan with limited apps and AI usage.", "Team databases")

# 7. Automation -------------------------------------------------------------
tool("n8n", "automation", "Open-source workflow automation; describe flows in plain language or use the visual builder.", "https://n8n.io", "Open source", "Free self-hosted forever; cloud free trial, paid plans for more executions.", "Privacy-friendly automation")
tool("Make", "automation", "Visual automation builder with AI-assisted setup.", "https://www.make.com", "Free tier", "Free plan with limited operations per month.", "Connecting many apps")
tool("Zapier AI", "automation", "Build automations with natural-language instructions.", "https://zapier.com/ai", "Free tier", "Free plan has limited tasks and two-step Zaps.", "Beginner automations")
tool("Pipedream", "automation", "Developer-friendly automation with code steps and AI helpers.", "https://pipedream.com", "Free tier", "Free tier with monthly execution limits.", "Code + automation")
tool("Activepieces", "automation", "Open-source no-code automation with AI pieces.", "https://www.activepieces.com", "Open source", "Free self-hosted community edition.", "Free Zapier alternative")
tool("Automatisch", "automation", "Open-source Zapier alternative you can self-host.", "https://automatisch.io", "Open source", "Free self-hosted edition.", "Simple self-hosted automation")
tool("Tray.ai", "automation", "AI + integration automation platform (Merlin AI assistant).", "https://tray.ai", "Free trial", "Free trial; full platform is paid.", "Business integrations")
tool("Workato", "automation", "Enterprise automation and integration platform.", "https://www.workato.com", "Paid", "No meaningful free tier — reference only.", "Enterprise iPaaS")
tool("Integrately", "automation", "One-click and prompt-assisted automation setup.", "https://integrately.com", "Free tier", "Free plan with limited automations/tasks.", "Quick preset automations")

# 8. AI agents --------------------------------------------------------------
tool("Dify", "ai-agents", "Open-source visual platform to build AI apps and agents with RAG and tools.", "https://dify.ai", "Open source", "Free self-hosted; cloud has a free sandbox tier with limits.", "Real AI apps with documents")
tool("Flowise", "ai-agents", "Open-source drag-and-drop builder for LangChain-based agents.", "https://flowiseai.com", "Open source", "Completely free and open source; model/API costs may apply.", "Visual agent flows")
tool("Langflow", "ai-agents", "Open-source visual framework for building and testing AI agents.", "https://www.langflow.org", "Open source", "Free open-source tool; model costs depend on provider.", "Experimenting with agents")
tool("Coze", "ai-agents", "Bot/agent builder with prompts, plugins, and workflows.", "https://www.coze.com", "Free tier", "Free tier with publishing limits; paid plans add more.", "Chatbots for social platforms")
tool("AnythingLLM", "ai-agents", "Open-source all-in-one app to chat with your documents and build AI apps.", "https://anythingllm.com", "Open source", "Free desktop/self-hosted edition; paid cloud optional.", "Private document chat")
tool("Open WebUI", "ai-agents", "Open-source self-hosted AI interface with tools, pipelines, and model support.", "https://github.com/open-webui/open-webui", "Open source", "Free and open source; needs a model (local or API).", "Self-hosted AI portal")
tool("LobeChat", "ai-agents", "Open-source chat UI with plugins, agents, and multi-model support.", "https://lobehub.com", "Open source", "Free open-source version; cloud service has paid tiers.", "Custom AI chat experience")
tool("LibreChat", "ai-agents", "Open-source ChatGPT-like client with agents and multi-provider support.", "https://www.librechat.ai", "Open source", "Free open source; model usage costs depend on provider.", "Multi-model chat client")
tool("LangChain", "ai-agents", "Popular open-source framework for building LLM applications in code.", "https://www.langchain.com", "Open source", "Free and open source; model/API costs apply.", "Building AI apps in Python/JS")
tool("LangGraph", "ai-agents", "Open-source library for building stateful, multi-step AI agents.", "https://langchain-ai.github.io/langgraph", "Open source", "Free and open source; model costs apply.", "Stateful agent workflows")
tool("Gradio", "ai-agents", "Python library to quickly build and share web UIs for AI models.", "https://www.gradio.app", "Open source", "Free and open source; optional paid Spaces hosting.", "Sharing ML demos")
tool("Streamlit", "ai-agents", "Python framework for building data/AI web apps quickly.", "https://streamlit.io", "Open source", "Free and open source; optional paid cloud hosting.", "Data apps and dashboards")

# 9. Games ------------------------------------------------------------------
tool("Rosebud AI", "games", "Prompt → playable game or 3D world directly in the browser.", "https://rosebud.ai", "Free credits", "Free credits to start; paid plans for more generation and commercial use.", "Instant game prototypes")
tool("Ludo.ai", "games", "AI game design assistant for ideas, mechanics, and asset generation.", "https://ludo.ai", "Free tier", "Free tier with limited credits; paid plans unlock more.", "Game ideation")
tool("Scenario", "games", "Generate consistent, style-matched game art and assets.", "https://www.scenario.com", "Free credits", "Free credits monthly; paid plans for more and commercial rights.", "Game art without an artist")
tool("GDevelop AI", "games", "No-code game maker with AI-assisted event generation.", "https://gdevelop.io", "Free", "Free and open source; paid plans add extra features.", "No-code 2D/3D games")
tool("Construct 3", "games", "Browser-based game builder with some AI helpers.", "https://www.construct.net", "Free tier", "Free starter plan with limits; paid plans unlock full features.", "Browser game development")
tool("Roblox Studio AI", "games", "AI-assisted scripting and creation inside Roblox Studio.", "https://create.roblox.com", "Free", "Free to use with a Roblox account.", "Roblox experiences")
tool("Unity Muse", "games", "AI assistant for Unity game development (chat, texture/sprite generation).", "https://unity.com/muse", "Free trial", "Limited free access; full use requires a Unity paid plan.", "Unity development")
tool("Unity Sentis", "games", "Run neural networks inside Unity games for AI features.", "https://unity.com/sentis", "Free / package", "Available as a package; check licensing for commercial use.", "In-game AI")
tool("Godot Engine", "games", "Open-source game engine; pair it with any AI chat for code help.", "https://godotengine.org", "Open source", "Completely free and open source, no royalties.", "Learning real game development")
tool(
    "Seele AI",
    "games",
    "AI game maker that turns a text or image prompt into a playable browser game with code, 3D assets and audio, then refines it through chat.",
    "https://www.seeles.ai/",
    "Free credits",
    "Free sign-up includes starter Koins (no credit card) for basic browser games, sharing and Seele03-Flash. Full game generation, project downloads and advanced models require a paid Standard or higher plan; commercial use requires Pro or higher; the Seele API is billed separately.",
    "Prototyping and playtesting a web game with testers",
    pricing="https://www.seeles.ai/upgrade",
    affiliation="Submitted by AleksChen, who disclosed in PR #3 that they work on Seele AI.",
    pros=[
        "Generates a playable browser game from text or images, including code, 3D assets and audio.",
        "Conversational editing applies changes with versioned rollback and a shareable play link.",
        "Official native export targets include Unity, Unreal, Godot and Three.js (project downloads require a paid plan).",
        "Starter credits are available on sign-up without a credit card.",
    ],
    cons=[
        "Project downloads, full game generation and advanced models require a paid Standard or higher plan.",
        "Commercial use requires an active Pro or higher subscription and compliance with the Terms; users retain ownership but grant Seele a broad licence including model training (email opt-out available).",
        "Proprietary platform, not open source; the Seele API is billed separately; the service is unavailable in mainland China and allows one signed-in device at a time.",
    ],
    install_override=[
        "Open https://www.seeles.ai/ and sign up for a free account (starter Koins, no credit card).",
        "Choose the browser Workspace (a desktop app is also available) and start from a text or image prompt.",
        "Playtest the generated game directly in the browser and refine it through conversational edits.",
        "Share the generated play link with testers; use version rollback if an edit breaks the game.",
        "To download or export a native Unity, Unreal, Godot or Three.js project, check your plan — project downloads require a paid subscription.",
    ],
    prompt="Make a simple 2D platformer where a character collects coins, avoids spikes, and shows a score counter. Give me a playable browser link so I can test the controls.",
)

# 10. Local models ----------------------------------------------------------
tool("Ollama", "local-models", "Run open coding models locally with a simple command — the easiest entry to local AI.", "https://ollama.com", "Open source", "Free and open source; you only pay for your hardware/electricity.", "Private, free coding help", install_override=[
    "Linux/macOS: `curl -fsSL https://ollama.com/install.sh | sh`",
    "Windows: download the installer from ollama.com.",
    "Pull a code model: `ollama pull qwen2.5-coder`",
    "Chat: `ollama run qwen2.5-coder` then type your coding prompt.",
    "Connect it to VS Code via Continue or Cline for in-editor help.",
])
tool("LM Studio", "local-models", "Desktop app to discover and run local models with a chat UI and OpenAI-compatible server.", "https://lmstudio.ai", "Free", "Free app; models are free to download (check each model's license).", "GUI-based local models", install_override=[
    "Download LM Studio for your OS from lmstudio.ai.",
    "Install and open it.",
    "Search for a code model (e.g. Qwen2.5 Coder) and download it.",
    "Open the chat tab and start prompting — no account required.",
])
tool("GPT4All", "local-models", "Free local AI chat that runs on ordinary laptops.", "https://gpt4all.io", "Free", "Free app and free models; no account or API key needed.", "Low-spec machines", install_override=[
    "Download GPT4All from gpt4all.io and install it.",
    "Choose and download a bundled model.",
    "Start chatting and ask for code or explanations.",
])
tool("Qwen2.5-Coder", "local-models", "Open-weight code model family from Alibaba, strong at coding tasks.", "https://huggingface.co/Qwen", "Open source", "Free open weights; run via Ollama, LM Studio, or your own setup.", "Local code generation", install_override=[
    "Install Ollama first (see the Ollama guide).",
    "Run `ollama pull qwen2.5-coder`",
    "Run `ollama run qwen2.5-coder` and ask a coding question.",
])
tool("DeepSeek-Coder / DeepSeek-V3", "local-models", "Open-weight code models known for strong performance at low cost.", "https://github.com/deepseek-ai", "Open source", "Free open weights; hosted API is separately billed.", "High-quality local code", install_override=[
    "Install Ollama or LM Studio.",
    "Pull a DeepSeek code model, e.g. `ollama pull deepseek-coder`.",
    "Prompt it to write or review code locally.",
])
tool("StarCoder2", "local-models", "Open-source code model by BigCode / Hugging Face.", "https://huggingface.co/bigcode", "Open source", "Free open weights under a permissive license.", "Open research model", install_override=[
    "Install Ollama or Hugging Face Transformers.",
    "Download a StarCoder2 variant and run it locally.",
    "Use it for completions or code generation.",
])
tool("CodeLlama", "local-models", "Meta's open family of code-focused Llama models.", "https://www.llama.com", "Open source", "Free weights under the Llama license (some usage conditions apply).", "Versatile local coding", install_override=[
    "Install Ollama: `ollama pull codellama`",
    "Run `ollama run codellama` and ask for code.",
])
tool("Codestral", "local-models", "Mistral's code model with a free tier for qualified users.", "https://mistral.ai/products/codestral", "Free tier", "Free tier for qualifying users/requests; otherwise API is paid.", "Mistral code model", install_override=[
    "Check eligibility for the free tier on the official site.",
    "Get an API key or download open weights where available.",
    "Connect it to Continue/Cline or use the playground.",
])
tool("text-generation-webui", "local-models", "Open-source web UI for running local language models with many options.", "https://github.com/oobabooga/text-generation-webui", "Open source", "Free and open source; model weights may have their own licenses.", "Advanced local setup", install_override=[
    "Clone the repo: `git clone https://github.com/oobabooga/text-generation-webui.git`",
    "Run the one-click installer for your OS.",
    "Download a code-capable model through the Model tab.",
    "Start the server and use the chat tab.",
])

# 11. Learn -----------------------------------------------------------------
tool("Scratch", "learn", "Visual block-based coding from MIT — the gentlest possible intro to program logic.", "https://scratch.mit.edu", "Free", "Completely free.", "Absolute beginners and kids")
tool("Code.org", "learn", "Free guided courses including introductory AI and prompt activities.", "https://code.org", "Free", "Completely free.", "School-age beginners")
tool("freeCodeCamp", "learn", "Full free coding curriculum with projects and certifications.", "https://www.freecodecamp.org", "Free", "Completely free, no ads/paywall.", "Structured self-study")
tool("Replit Learn", "learn", "Interactive browser-based coding lessons and practice.", "https://replit.com/learn", "Free tier", "Free lessons; extra compute/workspace features may be paid.", "Learning by doing")
tool("CodePen", "learn", "Write HTML/CSS/JavaScript in the browser and see results instantly.", "https://codepen.io", "Free tier", "Free public pens; private pens require Pro.", "Front-end practice")
tool("Khan Academy", "learn", "Free lessons in programming and computer science.", "https://www.khanacademy.org", "Free", "Completely free.", "Beginner CS concepts")
tool("CS50", "learn", "Harvard's famous introductory computer science course, audit free on edX.", "https://cs50.harvard.edu", "Free to audit", "Audit free; verified certificate costs extra.", "Serious beginners")
tool("MDN Web Docs", "learn", "The authoritative free reference for HTML, CSS, JavaScript, and web APIs.", "https://developer.mozilla.org", "Free", "Completely free and open.", "Looking things up")


# ---------------------------------------------------------------------------
# Generate files
# ---------------------------------------------------------------------------
def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


os.makedirs(os.path.join(ROOT, "docs", "tools"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "docs", "categories"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "scripts"), exist_ok=True)

# validate unique slugs
slugs = [t["slug"] for t in TOOLS]
assert len(slugs) == len(set(slugs)), "Duplicate slugs found"

for t in TOOLS:
    cat = t["category"]
    cat_title = CATS[cat][0]
    tmpl = CAT_TEMPLATES[cat]
    install = t.get("install_override") or [step.format(url=t["url"]) for step in tmpl["install"]]
    pros = t.get("pros") or tmpl["pros"]
    cons = t.get("cons") or tmpl["cons"]
    prompt = t.get("prompt") or tmpl["prompt"]

    lines = []
    lines.append(f"# {t['name']}")
    lines.append("")
    lines.append(f"> {t['description']}")
    lines.append("")
    lines.append(f"| | |")
    lines.append(f"|---|---|")
    lines.append(f"| **Category** | [{cat_title}](../categories/{cat}.md) |")
    lines.append(f"| **Free status** | {t['free_status']} |")
    lines.append(f"| **Best for** | {t['best_for'] or 'General use'} |")
    lines.append(f"| **Official site** | [{t['url']}]({t['url']}) |")
    lines.append(f"| **Pricing / limits** | [Check current pricing]({t['pricing']}) |")
    if t.get('affiliation'):
        lines.append(f"| **Contributor disclosure** | {t['affiliation']} |")
    lines.append("")
    lines.append("## Overview")
    lines.append("")
    lines.append(t["description"])
    lines.append("")
    lines.append("## Free plan & limits")
    lines.append("")
    lines.append(f"- **Status:** {t['free_status']}")
    lines.append(f"- **Details:** {t['limits']}")
    lines.append(f"- **Always verify current limits on the [official pricing page]({t['pricing']})** — free tiers change often.")
    lines.append("")
    lines.append("## Advantages")
    lines.append("")
    for p in pros:
        lines.append(f"- {p}")
    lines.append("")
    lines.append("## Limitations / things to watch")
    lines.append("")
    for c in cons:
        lines.append(f"- {c}")
    lines.append("")
    lines.append("## How to get started / install")
    lines.append("")
    for i, step in enumerate(install, 1):
        lines.append(f"{i}. {step}")
    lines.append("")
    lines.append("## Example prompt")
    lines.append("")
    lines.append("```text")
    lines.append(prompt)
    lines.append("```")
    lines.append("")
    lines.append("## Tips for beginners")
    lines.append("")
    lines.append("- Start with a tiny project. Ask for one change at a time.")
    lines.append("- If the result is wrong, explain what is wrong and ask for a fix rather than starting over.")
    lines.append("- When using an AI-generated tool for something important, review the code before publishing.")
    lines.append("")
    lines.append("## See also")
    lines.append("")
    siblings = [x for x in TOOLS if x["category"] == cat and x["slug"] != t["slug"]][:4]
    for s in siblings:
        lines.append(f"- [{s['name']}]({s['slug']}.md)")
    lines.append("")
    lines.append("[← Back to full index](../../README.md)")
    lines.append("")

    with open(os.path.join(ROOT, "docs", "tools", t["slug"] + ".md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

# Category pages
for cat, (title, desc) in CATS.items():
    cat_tools = [t for t in TOOLS if t["category"] == cat]
    lines = [f"# {title}", "", desc, "", f"**{len(cat_tools)} tools in this category.**", "",
             "| Tool | Free status | Best for | Guide |", "|---|---|---|---|"]
    for t in cat_tools:
        lines.append(f"| {t['name']} | {t['free_status']} | {t['best_for'] or 'General use'} | [Guide](../tools/{t['slug']}.md) |")
    lines += ["", "[← Back to full index](../../README.md)", ""]
    with open(os.path.join(ROOT, "docs", "categories", cat + ".md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

# README
lines = []
lines.append("# Free Vibe Coding AI Tools")
lines.append("")
lines.append("> A beginner-friendly, all-in-one directory of **prompt-to-app AI tools** — with a separate guide, install steps, free-tier limits, and advantages for every tool.")
lines.append("")
lines.append("**[Browse the interactive website →](https://chavansrikar.github.io/vibe-coding-tools/)** — search and filter every guide in plain English, with honest free limits, starter steps and copyable prompts.")
lines.append("")
lines.append("**Vibe coding** means describing what you want in plain English and letting AI write the code. This repo collects **{} tools** across **{} categories**.".format(len(TOOLS), len(CATS)))
lines.append("")
lines.append("> [!NOTE]")
lines.append("> Free plans, credits, and limits change frequently. Every guide links to the official pricing page — always verify before relying on a free tier.")
lines.append("")
lines.append("## Download the PDF")
lines.append("")
lines.append("[Download the complete 13-page PDF guide](docs/Free_Vibe_Coding_Tools.pdf) — same 155 tools, with free status, key limits, and advantages in a printable reference.")
lines.append("")
lines.append("## Quick start (3 steps)")
lines.append("")
lines.append("1. **No coding yet?** Open [ChatGPT](docs/tools/chatgpt.md) or [Claude](docs/tools/claude.md) and ask it to explain any term you don't know.")
lines.append("2. **Want an app fast?** Try [Lovable](docs/tools/lovable.md) or [Bolt.new](docs/tools/bolt-new.md). Type a description, get a working app, then iterate.")
lines.append("3. **Want to learn to code?** Use [Cursor](docs/tools/cursor.md) or [Trae](docs/tools/trae.md) alongside an AI chat.")
lines.append("")
lines.append("### Example first prompt")
lines.append("")
lines.append("```text")
lines.append("Build a simple to-do list website with a title, an input box, an Add button, and the ability to mark tasks done. Use bright, friendly colors.")
lines.append("```")
lines.append("")
lines.append("Then change **one thing at a time**: \"make the button blue\", \"save tasks in the browser\", etc.")
lines.append("")
lines.append("## Categories")
lines.append("")
for cat, (title, desc) in CATS.items():
    n = len([t for t in TOOLS if t["category"] == cat])
    lines.append(f"- [{title}](docs/categories/{cat}.md) — {n} tools. {desc}")
lines.append("")
lines.append("## All tools")
lines.append("")
lines.append("| Tool | Category | Free status | Best for | Guide |")
lines.append("|---|---|---|---|---|")
for t in TOOLS:
    cat_title = CATS[t["category"]][0]
    lines.append(f"| {t['name']} | {cat_title} | {t['free_status']} | {t['best_for'] or 'General use'} | [Guide](docs/tools/{t['slug']}.md) |")
lines.append("")
lines.append("## What's in every tool guide")
lines.append("")
lines.append("- Overview and official links")
lines.append("- Free plan & limits (with a link to check current pricing)")
lines.append("- Advantages")
lines.append("- Limitations / things to watch")
lines.append("- Step-by-step install / get-started instructions")
lines.append("- An example prompt you can copy")
lines.append("- Beginner tips and related tools")
lines.append("")
lines.append("## How to choose")
lines.append("")
lines.append("| Goal | Recommended tools |")
lines.append("|---|---|")
lines.append("| App from one sentence | Lovable, Bolt.new, Emergent, Softgen, Trae |")
lines.append("| Nice-looking website | Framer AI, v0, Relume, Wix AI |")
lines.append("| Learn real coding too | Cursor, Trae + ChatGPT / Claude |")
lines.append("| Mobile app | FlutterFlow, Glide, AppSheet, Thunkable |")
lines.append("| Automate tasks | n8n, Make, Zapier AI, Activepieces |")
lines.append("| AI agents / chatbots | Dify, Coze, Flowise, Langflow |")
lines.append("| Games & 3D | Rosebud AI, GDevelop, Spline, Roblox Studio AI |")
lines.append("| Zero cost, no signup hassles | Scratch, CodePen, ChatGPT, Gemini, Ollama |")
lines.append("")
lines.append("## Repo structure")
lines.append("")
lines.append("```text")
lines.append(".")
lines.append("├── README.md                 # this file")
lines.append("├── CONTRIBUTING.md")
lines.append("├── LICENSE                   # MIT")
lines.append("├── data/tools.json           # all tool data in one place")
lines.append("├── scripts/build_repo.py     # regenerates all guides from tools.json")
lines.append("├── scripts/build_site.py     # builds the static website in docs/")
lines.append("└── docs/")
lines.append("    ├── index.html            # generated website shell")
lines.append("    ├── site-data.js          # generated website data")
lines.append("    ├── assets/               # hand-written website CSS, JS and icon")
lines.append("    ├── beginner-walkthrough.md")
lines.append("    ├── categories/           # one page per category")
lines.append("    └── tools/                # one guide per tool")
lines.append("```")
lines.append("")
lines.append("## Regenerating the guides and website")
lines.append("")
lines.append("All content is generated from the data files. Edit the data, then run:")
lines.append("")
lines.append("```bash")
lines.append("python3 scripts/build_repo.py")
lines.append("```")
lines.append("")
lines.append("That rebuilds the full directory, Priority 30, AI tools extra and the static website (`docs/index.html` + `docs/site-data.js`). To rebuild only the website, run `python3 scripts/build_site.py`; `python3 scripts/build_site.py --check` verifies the generated site is in sync.")
lines.append("")
lines.append("## Contributing")
lines.append("")
lines.append("Found a broken link or outdated limit? See [CONTRIBUTING.md](CONTRIBUTING.md), or suggest a tool through the [website form](https://chavansrikar.github.io/vibe-coding-tools/#/contribute). Pull requests welcome.")
lines.append("")
lines.append("## License")
lines.append("")
lines.append("MIT — see [LICENSE](LICENSE). Tool names and trademarks belong to their respective owners.")
lines.append("")
with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

# Beginner walkthrough
walk = """# Beginner walkthrough: your first vibe-coded app

This guide walks you through building your first app without prior coding experience.

## Step 1 — Pick a browser tool
Choose [Lovable](tools/lovable.md) or [Bolt.new](tools/bolt-new.md). Both work in the browser with a free tier.

## Step 2 — Write a specific prompt
Bad: "make me an app"
Good: "Build a simple to-do list website with a title, an input box, an Add button, and a way to mark tasks done. Use bright colors."

Specific prompts produce much better results.

## Step 3 — Iterate one change at a time
Ask for one thing at a time:
- "Add a delete button to each task."
- "Save the tasks so they stay after refreshing the page."
- "Make the background light blue."

## Step 4 — Understand what was built
Open the generated code and ask [ChatGPT](tools/chatgpt.md):
"Explain what each file in this project does, in simple terms."

## Step 5 — Export and host
Use the tool's Export or Publish button. Most offer a free subdomain.

## Step 6 — Keep learning
- Practice small changes daily.
- Read the [MDN Web Docs](tools/mdn-web-docs.md) when you see unfamiliar HTML/CSS/JS.
- Try an AI editor like [Cursor](tools/cursor.md) once you want more control.

## Common mistakes
- Asking for a huge app in one prompt — start small.
- Accepting code you don't understand — ask the AI to explain it.
- Forgetting to check free-tier limits before building something big.

[← Back to full index](../README.md)
"""
with open(os.path.join(ROOT, "docs", "beginner-walkthrough.md"), "w", encoding="utf-8") as f:
    f.write(walk)

contrib = """# Contributing

Thanks for helping improve this list!

**Website:** <https://chavansrikar.github.io/vibe-coding-tools/> — browse, search and filter all 212 guides in plain English, and suggest a tool through the pre-filled GitHub form.

## Ways to contribute
- Fix a broken link or outdated free-tier limit.
- Add a new tool through the [Add an AI tool issue form](https://github.com/chavansrikar/vibe-coding-tools/issues/new?template=add-tool.yml) or the website's [Suggest a tool](https://chavansrikar.github.io/vibe-coding-tools/#/contribute) page (open an issue first so we can avoid duplicates).
- Report a changed free plan with the [Update a tool issue form](https://github.com/chavansrikar/vibe-coding-tools/issues/new?template=update-tool.yml).
- Improve an install guide with clearer steps.

## Adding a tool
1. Edit the matching data file: `data/tools.json`, `data/priority_tools.json` or `data/ai_tools_extra.json` (see the track table below). Entries need: name, slug, url, pricing, free_status, limits, best_for, and category for the full directory.
2. Run `python3 scripts/validate.py`.
3. Run `python3 scripts/build_repo.py` to regenerate all guides and the website, or run the matching build script plus `python3 scripts/build_site.py`.
4. Commit the data file, the generated guides and the regenerated website files (`docs/index.html`, `docs/site-data.js`).

## Website
The public website lives in `docs/` and is published with GitHub Pages. `python3 scripts/build_site.py` generates `docs/index.html` and `docs/site-data.js` from the three data files and the generated guides; `docs/assets/` holds the hand-written CSS, JS and icon. Do not edit generated website files by hand.

## Style
- Keep descriptions beginner-friendly and jargon-free.
- Never state exact prices — they change. Describe limits qualitatively and link to official pricing.
- Be honest: mark paid/reference-only tools clearly.
- Include an affiliation note when you work on or built a listed tool.
- No personal data, real credentials or private account names.
- Respect the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security policy](SECURITY.md).

## License
By contributing you agree your work is licensed under the MIT License.
"""
with open(os.path.join(ROOT, "CONTRIBUTING.md"), "w", encoding="utf-8") as f:
    f.write(contrib)

license_text = """MIT License

Copyright (c) 2026 Chavan Srikar

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Note: tool names, logos, and trademarks belong to their respective owners.
This repo is an independent educational list and is not affiliated with any tool.
"""
with open(os.path.join(ROOT, "LICENSE"), "w", encoding="utf-8") as f:
    f.write(license_text)

# data/tools.json
with open(os.path.join(ROOT, "data", "tools.json"), "w", encoding="utf-8") as f:
    json.dump({"categories": [{"key": k, "title": v[0], "description": v[1]} for k, v in CATS.items()], "tools": TOOLS}, f, indent=2, ensure_ascii=False)

# Keep both supplementary tracks in sync after the main 155-tool index is written.
# These scripts run their generation at import time.
import build_priority  # noqa: F401
import build_extra  # noqa: F401

# Rebuild the static website in docs/ from the three tracks and their guides.
import build_site
build_site.main([])

# copy generator into repo scripts (with a loader that reads json if present)
gen_source = open(__file__, "r", encoding="utf-8").read()
with open(os.path.join(ROOT, "scripts", "build_repo.py"), "w", encoding="utf-8") as f:
    f.write(gen_source)

print("Tools:", len(TOOLS))
print("Files written to", ROOT)
