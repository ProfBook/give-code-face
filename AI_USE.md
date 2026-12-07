# AI Use

## Platform and model

| | |
|---|---|
| **Platform** | Google Antigravity (agentic AI coding assistant app, macOS) |
| **Model** | Claude Opus 5.5 (Medium) |
| **Other AI tools used** | Antigravity's built-in browser agent (running on a lighter "Flash" model) took the screenshots in `screenshots/`. The Gemini API was **not** used: there was no API key set up, so the README was written by the main model, copying the style of my comments in `main.py`. |
| **Non-AI tools** | PyScript 2025.11.2 (runs the Python in the browser), Mermaid flowchart syntax, rendered to `plan.png` with the Kroki web service (kroki.io), GitHub Pages (hosting) |

## First three prompts (verbatim)

**Prompt 1** (with `main.py` attached)

> Here is my Python program. Build a simple, mobile-friendly web page that does exactly
> the same thing. Keep every rule, number and condition from my code the same. Don't
> add new features. Have it run in the browser using PyScript. Aim to oneshot this

**Prompt 2**

> Wrap it in a nicer layout and design

**Prompt 3**

> Make it shareable via a link; if possible
