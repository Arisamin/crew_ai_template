# CrewAI Project Template

This repository is a minimal, reusable template for building CrewAI-based projects. It includes a small directory layout, example configuration files and placeholder tools so you can copy this folder and implement your own agents, tasks and tools quickly.

Goals of this template:

- Provide a minimal runnable skeleton that integrates with CrewAI
- Show where to add agents, tasks and tools
- Keep sensitive files out of version control
- Demonstrate comprehensive documentation practices

## 📚 Documentation

This template includes two levels of documentation:

1. **Template Documentation** - Instructions for using this template
2. **Example Project Documentation** - A complete set of documentation from a real project

### Documentation Structure
- `docs/README.md` - Guide for creating your project documentation
- `docs/project_documents_example/` - Complete documentation set from a financial analysis system showing:
  - Project Overview
  - Technical Architecture
  - Development Guide
  - Model Integration
  - Best Practices
  
When using this template, use the example documentation as a reference for creating your own comprehensive project documentation.

Quick start
1. Copy this folder to a new project directory.
2. Update `pyproject.toml` with your project name and console scripts.
3. Edit `src/crew_template/config/agents.yaml` and `src/crew_template/config/tasks.yaml` to define your agents and tasks.
4. Implement your logic in `src/crew_template/crew.py` and add tools under `src/crew_template/tools/`.
5. Add required secrets to `.env` (see `.env.example`).

Running locally

Make sure you use a Python interpreter matching the `requires-python` in `pyproject.toml` and install dependencies via your preferred method (venv/pip, pipx, etc.).

To run the template runner (which imports `src` as a package):

```powershell
python run.py
```

This will import `src/` and call the `crew_template.main.run()` entrypoint which demonstrates how to call the crew.

What this template contains

- `src/crew_template/` — package with:
  - `crew.py` — a minimal CrewBase subclass with skeleton agents/tasks to fill in
  - `main.py` — lightweight CLI that demonstrates running your crew
  - `tools/` — example tool stubs (`custom_tool.py`, `search_tool.py`, `finance_tool.py`) for you to implement
- `config/` — example YAMLs showing how to configure agents and tasks
- `docs/` — optional documentation you can update

Security notes

1. Never commit real API keys or secrets. Use `.env` locally and keep it in `.gitignore`.
2. Use `.env.example` to show which environment variables are required (no real secrets).

Next steps after copying the template

1. Replace placeholders in `src/crew_template/crew.py` and `main.py` with your domain logic.
2. Implement or replace tools under `src/crew_template/tools/`.
3. Update `pyproject.toml` metadata and console scripts.
4. Optionally: initialize a git repository and push to a new remote GitHub repo.

If you'd like, I can automatically replace the placeholder tools with minimal stubs, add `.env.example`, and strip any project-specific documentation to make this folder a clean template. Ready to proceed?
