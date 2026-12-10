# 07 — Modules and Packages

Organize a growing commission application around responsibilities, manage dependencies, and verify behavior after refactoring.

- [Companion article](https://dev.to/jerrodmchenry/python-modules-and-packages-organizing-maintainable-software-21aj)
- [Notebook](lesson.ipynb)
- [Example project](example/)

## Run the project

Python 3.10+; standard library only. From this lesson directory:

```bash
cd example
python main.py
```

The generated `commission_report.json` overwrites an existing report. Use sample data only. Run the notebook from the lesson directory; it copies the example to a temporary directory for safe experiments.

## Engineering challenge

Design a CRM REST API integration. Identify responsibilities, dependencies, failure handling and acceptance criteria before writing code. Preserve the existing compensation policy and report format.
