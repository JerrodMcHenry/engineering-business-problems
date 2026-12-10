# 05 — Files and JSON

Learn how Python applications receive, process, and exchange information between business systems.

## Business Problem

A CRM exports sales records that a commission reporting application needs to process.

The application must load the data, validate records, calculate commissions, identify failures, and export a structured report.

## What You'll Learn

| Concept                | Practical Application                              |
| ---------------------- | -------------------------------------------------- |
| File handling          | Reading and writing business data                  |
| File modes             | Preventing unintended data loss                    |
| File paths             | Locating application files                         |
| Serialization          | Converting Python objects into JSON                |
| Deserialization        | Converting JSON into Python objects                |
| Data validation        | Identifying invalid incoming records               |
| Data contracts         | Establishing shared expectations between systems   |
| Data pipelines         | Moving and processing business information         |
| Separation of concerns | Keeping business logic independent of data sources |

## Learning Resources

- [Read the companion article](https://dev.to/jerrodmchenry/python-files-and-json-how-business-systems-exchange-data-3e06)
- [Open the Jupyter notebook](lesson.ipynb)

## Requirements

- Python 3.10 or newer
- Jupyter Notebook or VS Code with the Jupyter extension

All examples use the Python standard library.

## How to Use This Lesson

1. Read the companion article.
2. Open the notebook.
3. Run each code example in order.
4. Experiment with valid and invalid sales records.
5. Examine the generated JSON report.
6. Complete the independent practice exercise.

## Key Takeaway

Well-designed business logic should be independent of where its data comes from and where its results go.

## References

- [Python — Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Python — JSON](https://docs.python.org/3/library/json.html)
- [Python — pathlib](https://docs.python.org/3/library/pathlib.html)

## Navigation

- [Previous Lesson — Exception Handling](../04-exception-handling/README.md)
- [Back to Main Repository](../../README.md)

## AI Disclosure

AI tools assist in developing and reviewing educational content and code examples. Readers are encouraged to run the examples and independently evaluate the technical decisions.
