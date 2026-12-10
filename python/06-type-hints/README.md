# 06 — Python Type Hints

Learn how to design clearer software interfaces and communicate expectations between application components.

## Business Problem

A commission reporting application receives sales records from a CRM.

As the application grows, developers need consistent expectations about incoming information, internal data structures, function inputs, and calculation results.

## What You'll Learn

| Concept                 | Practical Application                     |
| ----------------------- | ----------------------------------------- |
| Type annotations        | Communicating function expectations       |
| Return annotations      | Defining expected results                 |
| Typed collections       | Describing business data                  |
| Union types             | Representing missing information          |
| TypedDict               | Defining structured records               |
| Static type checking    | Detecting type inconsistencies            |
| Runtime validation      | Establishing trust in external data       |
| Application boundaries  | Separating validation from business logic |
| AI-assisted development | Evaluating generated implementations      |

## Learning Resources

- [Read the companion article](https://dev.to/jerrodmchenry/python-type-hints-making-software-contracts-clearer-5ii)
- [Open the Jupyter notebook](lesson.ipynb)

## Requirements

- Python 3.10 or newer
- Jupyter Notebook or VS Code with the Jupyter extension
- Mypy (optional, for static type checking)

All runtime examples use the Python standard library.

## How to Use This Lesson

1. Read the companion article.
2. Run each notebook example in order.
3. Experiment with different inputs and annotations.
4. Observe the difference between type correctness and business correctness.
5. Complete the independent engineering challenge.

## Think Like an Engineer

The company expands internationally and begins receiving sales records in multiple currencies.

Consider how this affects:

- Data contracts
- Runtime validation
- Currency conversion
- Application responsibilities
- Business requirements
- Testing and AI-generated implementations

Define the requirements before writing the implementation.

## Key Takeaway

Type hints communicate software expectations, but validation and testing are necessary to verify that those expectations are met.

AI can help implement a solution. Engineers remain responsible for determining whether it is the right solution.
