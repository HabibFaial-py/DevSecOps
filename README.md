# 🛡️ Env Guard

> An AI-powered security CLI tool that audits projects for missing environment variables and exposed secrets.

Env Guard scans your codebase locally to locate unbound environment variable references and plain-text API secrets. It then leverages AI agents to generate tailored remediation plans and security advice right in your terminal.

---

## ✨ Features

- **🔍 Local Deterministic Scanning:** Detects missing `os.getenv` or `os.environ` variables without sending your raw source code to external servers.
- **🚨 Secret Leak Detection:** Identifies accidentally hardcoded API keys, database passwords, and private tokens before they reach production.
- **🤖 AI-Driven Remediation:** Provides actionable fix strategies powered by Gemini and CrewAI.
- **🎨 Interactive Terminal UI:** Built with Rich and Typer for clear tables, loading animations, and formatted output.
- **⚙️ Flexible API Key Management:** Supports CLI flags, system environment variables, and secure interactive terminal prompts.

---

## 🚀 Installation

Install directly from GitHub using `pip`:

```bash
pip install git+[https://github.com/YOUR-USERNAME/env-guard.git](https://github.com/YOUR-USERNAME/env-guard.git)