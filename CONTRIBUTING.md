# Contributing Guide

Thank you for your interest in contributing to FlyRank Task API.

## Getting Started

### 1. Fork the Repository

Click the **Fork** button on GitHub.

### 2. Clone Your Fork

```bash
git clone https://github.com/your-username/FlyRank-Task-API.git
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Project

```bash
uvicorn app.main:app --reload
```

---

## Coding Standards

- Follow PEP 8
- Use type hints
- Write descriptive commit messages
- Keep functions small and focused
- Add tests for new features

---

## Pull Requests

Before submitting a pull request, ensure:

- All tests pass
- The application starts successfully
- Code is formatted
- Documentation is updated when necessary

---

Thank you for helping improve this project.