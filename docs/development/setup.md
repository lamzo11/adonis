# Adonis — Development Environment Setup

## 1. Purpose

This document explains how to prepare a development environment for contributing to Adonis.

It covers repository setup, Python environment preparation, backend execution, Git workflow,
and development conventions.

## 2. Development environment

The current development environment uses:

| Component | Technology |
|---|---|
| Operating system | Ubuntu 24.04 LTS |
| Python | 3.12 |
| Backend framework | FastAPI |
| Language model runtime | Ollama |
| HTTP client | HTTPX |
| Configuration | Pydantic Settings |
| Version control | Git |
| IDE | Any Python-compatible editor |

Windows developers may use Ubuntu through WSL2.

## 3. Repository setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/adonis.git
cd adonis
```

Replace `YOUR_USERNAME` with the repository owner's GitHub username or organization.

Verify the current Git branch:

```bash
git branch
```

The main development branch is currently `main`.

## 4. Python environment

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the current backend dependencies:

```bash
pip install fastapi uvicorn httpx pydantic-settings
```

Use the project's virtual environment for all Python development commands.

A dependency manifest and lockfile are planned improvements.

## 5. Environment configuration

Create the local environment file:

```bash
cp .env.example .env
```

Generate a secure API token:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Configure the generated token in `.env`.

Refer to `docs/getting-started/configuration.md` for the complete list of configuration variables.

Never commit `.env` or other sensitive credentials.

## 6. Ollama setup

Install Ollama and download the configured language model.

For the current development configuration:

```bash
ollama pull qwen3:4b
```

Verify the model:

```bash
ollama list
```

Verify that the local API responds:

```bash
curl http://127.0.0.1:11434/api/tags
```

The backend requires a reachable Ollama service to process chat requests.

## 7. Running the backend

From the repository root, activate the virtual environment and run:

```bash
python -m uvicorn backend.app.main:app --reload
```

The development API is available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

The development server should remain bound to localhost.

## 8. Repository structure

The current project structure includes:

```text
adonis/
├── backend/
│   └── app/
│       ├── core/
│       │   ├── config.py
│       │   └── security.py
│       ├── intelligence/
│       │   ├── providers/
│       │   │   └── ollama.py
│       │   └── provider.py
│       ├── memory/
│       │   └── conversation.py
│       └── main.py
├── docs/
│   ├── api/
│   ├── architecture/
│   ├── decisions/
│   ├── development/
│   ├── getting-started/
│   └── security/
├── data/
├── .env.example
├── .gitignore
├── README.md
├── SECURITY.md
└── CHANGELOG.md
```

The structure may evolve as additional modules are introduced.

## 9. Git workflow

Adonis uses Git for version control.

Before starting work:

```bash
git status
git pull
```

Create a feature branch for new functionality:

```bash
git switch -c feature/your-feature-name
```

For bug fixes:

```bash
git switch -c fix/your-fix-name
```

After making changes:

```bash
git status
git add .
git commit -m "Describe your changes"
```

Push the branch:

```bash
git push -u origin feature/your-feature-name
```

Review changes before staging them, particularly to ensure that secrets, local databases,
and personal files are not included.

## 10. Development workflow

A typical development task should follow these steps:

1. Understand the requirement.
2. Identify the affected component.
3. Review existing interfaces and dependencies.
4. Implement the smallest reasonable change.
5. Run relevant tests.
6. Review the Git diff.
7. Update documentation if necessary.
8. Commit the changes.

Avoid introducing unnecessary dependencies or coupling unrelated components.

## 11. Security requirements

All contributors must follow the project's security principles.

In particular:

- Never commit credentials or private configuration.
- Do not expose the development API to untrusted networks.
- Do not introduce unrestricted shell or filesystem access.
- Treat external content as untrusted input.
- Keep authorization enforcement in the backend.
- Do not allow the language model to grant itself permissions.

Refer to `SECURITY.md` and the security documentation for additional requirements.

## 12. Current development limitations

The current codebase is an early-stage prototype.

The following capabilities remain under development:

- Persistent database storage.
- Long-term memory.
- Application service separation.
- Device authorization.
- Security gateway.
- Tool execution framework.
- Automated test suite.
- Frontend dashboard.

Contributors should not assume these components already exist.

## 13. Documentation maintenance

When changing the application:

- Update architecture documentation when component boundaries change.
- Update API documentation when endpoints change.
- Update configuration documentation when settings change.
- Update security documentation when security controls change.
- Update `CHANGELOG.md` for notable project changes.

## 14. Development philosophy

Adonis should be developed incrementally.

The primary objectives are maintainability, modularity, privacy, security, and portability.

A feature should not be introduced at the expense of these foundational principles.
