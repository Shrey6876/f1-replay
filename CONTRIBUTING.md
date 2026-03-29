# 🤝 Contributing to F1 Replay

First off, thanks for taking the time to contribute! 🎉

The following is a set of guidelines for contributing to F1 Replay. These are mostly guidelines, not rules — use your best judgment.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Style Guide](#style-guide)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)

## Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/) Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### 🐛 Reporting Bugs

- Use the [Bug Report](.github/ISSUE_TEMPLATE/bug_report.md) issue template
- Include your Python version, OS, and Streamlit version
- Add screenshots if the issue is visual

### 💡 Suggesting Features

- Use the [Feature Request](.github/ISSUE_TEMPLATE/feature_request.md) issue template
- Describe the use case and expected behavior
- Indicate if you'd be willing to implement it

### 🔧 Code Contributions

1. Check [open issues](../../issues) for something interesting
2. Comment on the issue to let others know you're working on it
3. Fork → Branch → Code → PR

## Development Setup

```bash
# Clone your fork
git clone https://github.com/Shrey6876/f1-replay.git
cd f1-replay

# Create venv
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

## Style Guide

### Python
- Follow [PEP 8](https://peps.python.org/pep-0008/)
- Use type hints where practical
- Keep functions small and focused
- Docstrings for all public functions

### CSS (in `styles.py`)
- Group styles by component with clear section headers
- Use CSS custom properties for repeated values
- Comment non-obvious styling decisions

## Commit Messages

We follow [Conventional Commits](https://www.conventionalcommits.org/):

| Prefix | Usage |
|--------|-------|
| `feat:` | New feature |
| `fix:` | Bug fix |
| `docs:` | Documentation only |
| `style:` | CSS/formatting changes (no logic change) |
| `refactor:` | Code restructuring |
| `perf:` | Performance improvement |
| `test:` | Adding/fixing tests |
| `chore:` | Tooling, CI, dependencies |

**Examples:**
```
feat: add DRS zone overlay to track map
fix: resolve telemetry gap when driver pits
docs: update deployment instructions for Railway
```

## Pull Request Process

1. **Branch naming**: `feat/description`, `fix/description`, `docs/description`
2. **Fill out** the [PR template](.github/PULL_REQUEST_TEMPLATE.md) completely
3. **Keep PRs focused** — one feature or fix per PR
4. **Test locally** before submitting — run the app and verify your changes
5. **Update docs** if your changes affect the README or user-facing behavior

### Review Criteria

- [ ] Code follows the style guide
- [ ] No unnecessary dependencies added
- [ ] App runs without errors
- [ ] UI changes maintain the dark/glassmorphism design language
- [ ] Commit messages follow conventions

---

Thank you for making F1 Replay better! 🏎️💨
