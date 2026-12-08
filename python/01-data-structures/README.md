# 01 — Python Data Structures

When to use lists, dictionaries, sets, and tuples — and why.

## The Business Problem

Imagine you're building an integration between two CRM systems.

Your application needs to:

- Store and process customer records.
- Retrieve customers by their unique IDs.
- Identify duplicate and missing records.
- Distinguish records from different platforms.

Each requirement presents a different engineering problem. Choosing the right data structure can make the solution simpler and more efficient.

## What You'll Learn

| Concept                   | Business Application                  |
| ------------------------- | ------------------------------------- |
| Lists                     | Processing customer records           |
| Dictionaries              | Efficient customer lookups            |
| Sets                      | Deduplication and data reconciliation |
| Tuples                    | Composite identifiers                 |
| Big O notation            | Understanding performance             |
| Time and space complexity | Evaluating engineering trade-offs     |

## Learning Resources

- [Read the companion article](https://dev.to/jerrodmchenry/choosing-the-right-python-data-structure-a-real-world-business-approach-cnd)
- [Open the Jupyter notebook](lesson.ipynb)

## Getting Started

Requirements:

- Python 3.10 or newer
- Jupyter Notebook or VS Code with the Jupyter extension

The examples use Python's standard library. No additional Python packages are required for the lesson code.

Open `lesson.ipynb` and run the cells in order.

## How to Approach This Lesson

Don't just run the code and move on.

Change the customer IDs, introduce duplicates, increase the amount of data, and observe what happens.

Focus on understanding why each data structure was selected and when an alternative might be more appropriate.

## Key Takeaway

Choose a data structure based on what your application needs to do with the data, not simply which data structure you know how to use.

## References

- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Built-in Types](https://docs.python.org/3/library/stdtypes.html)
- [Python Time Complexity](https://wiki.python.org/moin/TimeComplexity)

---

Part 01 of [Engineering Through Business Problems](../../README.md).

Developed with AI assistance.
