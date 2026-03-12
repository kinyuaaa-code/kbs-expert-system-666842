# Course Eligibility Expert System
## Forward and Backward Chaining Implementation

### APT 3020B – Knowledge-Based Systems
### Practical Assignment

---

## Table of Contents
1. [Problem Description](#problem-description)
2. [Knowledge Base Design](#knowledge-base-design)
3. [Rules Definition](#rules-definition)
4. [Implementation Details](#implementation-details)
5. [Forward Chaining Algorithm](#forward-chaining-algorithm)
6. [Backward Chaining Algorithm](#backward-chaining-algorithm)
7. [How to Run the Program](#how-to-run-the-program)
8. [Test Cases](#test-cases)
9. [Sample Output](#sample-output)
10. [File Structure](#file-structure)
11. [Bonus Feature](#bonus-feature)

---

## Problem Description

This project implements a rule-based Knowledge-Based System (KBS) that determines student eligibility for university courses based on completed prerequisites and GPA. The system demonstrates two fundamental inference mechanisms in expert systems:

- **Forward Chaining**: Data-driven reasoning that starts with known facts and derives all possible conclusions
- **Backward Chaining**: Goal-driven reasoning that starts with a query and works backwards to verify if it can be proved

The system evaluates eligibility for courses such as Data Structures, Algorithms, Machine Learning Basics, Advanced AI, and Database Systems based on prerequisite courses and GPA requirements.

---

## Knowledge Base Design

### Facts Representation

Facts are stored as tuples in a set data structure, where each tuple follows the format: `(fact_type, value)`

| Fact Type | Values | Description |
|-----------|--------|-------------|
| `student` | String | Student name |
| `completed` | Course name | Courses completed by student |
| `gpa` | Float | Student's GPA |
| `gpa_range` | low/high/excellent/medium | Categorized GPA range |
| `eligible` | Course name | Courses student is eligible for |
| `not_eligible` | Course name | Courses student is NOT eligible for |
| `status` | String | Special status flags (e.g., low_gpa_restriction) |

### Example Facts
```python
('student', 'Alice')
('completed', 'Programming I')
('gpa', 3.2)
('gpa_range', 'high')
('eligible', 'Data Structures')
