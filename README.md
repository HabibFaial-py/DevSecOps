<div align="center">

# 🛡️ Env Guard

**A universal, AI-powered security CLI to audit codebases for exposed secrets and unconfigured environment variables.**

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

</div>

---

## ⚡ Overview

**Env Guard** prevents credential leaks and deployment failures by analyzing your local project files for missing environment variables and plain-text API keys. It pairs deterministic static analysis with Google Gemini via CrewAI to deliver instant terminal diagnostics and actionable security remediation plans.

---

## ✨ Core Features

- **🌐 Multi-Language Static Scanning:** Parses environment variable calls across Python (`os.getenv`), JavaScript/TypeScript (`process.env`), Go (`os.Getenv`), and Rust (`env::var`).
- **🚨 Secret Exposure Audit:** Detects hardcoded API keys, JWTs, and private tokens before they reach version control.
- **🤖 AI-Driven Remediation:** Generates tailored fix instructions and security recommendations using CrewAI and Gemini.
- **🎨 Interactive Terminal UI:** Leverages Rich and Typer for colored diagnostic tables, loading animations, and styled output panels.
- **🔒 Privacy-Conscious:** Scans your raw source code locally; only structured audit summaries are analyzed for remediation.

---

## 🚀 Quick Start

### Installation

Install globally using `pip`:

```bash
pip install git+[https://github.com/YOUR-USERNAME/env-guard.git](https://github.com/YOUR-USERNAME/env-guard.git)
```
To Run CrewAI + Gemini Scan
```bash
env-guard . --api-key YOUR_GEMINI_API_KEY
```
