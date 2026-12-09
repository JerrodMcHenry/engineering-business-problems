# 02 — Python Mutability and Copying

Understanding object references, mutability, and when to copy data.

## The Business Problem

Imagine you're building an integration between two CRM systems.

Your application retrieves customer records and prepares them for synchronization. However, modifying a prepared record unexpectedly changes the original data in memory.

Understanding how Python handles objects and references helps prevent these unintended changes.

## What You'll Learn

| Concept               | Business Application                          |
| --------------------- | --------------------------------------------- |
| Object references     | Understanding shared application state        |
| Mutability            | Preventing unintended data changes            |
| Equality vs. identity | Distinguishing equal data from shared objects |
| Shallow copying       | Updating top-level customer fields            |
| Deep copying          | Isolating nested customer data                |
| Data transformation   | Constructing targeted API payloads            |

## Companion Article

[Python Mutability: When a Small Change Causes a Big Problem](https://dev.to/jerrodmchenry/python-mutability-when-a-small-change-causes-a-big-problem-5c73)

Read the article for a practical explanation of object references, mutability, shallow copying, deep copying, and their applications in enterprise integrations.

## Interactive Notebook

[Open the Jupyter notebook](lesson.ipynb)

The notebook includes practical CRM examples, explanations, and assertions that demonstrate the behavior of each approach.

## Getting Started

Requirements:

- Python 3.10 or newer
- Jupyter Notebook or VS Code with the Jupyter extension

The examples use only Python's standard library.

Open `lesson.ipynb` and run the cells in order. Experiment with the customer records to see how different operations affect the original data.

## Key Takeaway

Before modifying an object, ask yourself:

**What else in my application might be using this object?**

Assignment, shallow copying, deep copying, and constructing new objects solve different problems. Choose the approach that matches your application's requirements.

## Further Reading

- [Python Assignment Statements](https://docs.python.org/3/reference/simple_stmts.html#assignment-statements)
- [Python Shallow and Deep Copy Operations](https://docs.python.org/3/library/copy.html)

## Navigation

- [Previous Lesson: Python Data Structures](../01-data-structures/)
- [Return to Main Repository](../../README.md)

---

Part 02 of **Engineering Through Business Problems**.

Developed with AI assistance as part of my technical learning journey.
