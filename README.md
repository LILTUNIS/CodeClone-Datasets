# Code Clone Detection Datasets

This repository contains datasets used in my first research article on **code clone detection**.  
Each file includes Python functions categorized by clone type and non-clone examples.

---

## 📂 Dataset Contents

- **Clone_type_1.py** – Type-1 clones (exact duplicates except for formatting or comments)  
- **Clone_type_2.py** – Type-2 clones (renamed identifiers and minor changes)  
- **Clone_type_3.py** – Type-3 clones (copied with statements added, modified, or removed)  
- **Clone_type_4.py** – Type-4 clones (semantically similar but syntactically different)  
- **Clone_non_type.py** – Non-clone pairs (negative examples for training/evaluation)  

---

## 🔎 Usage

These datasets are provided in `.py` format and can be imported into clone detection pipelines, static analysis tools, or machine learning models.

Example usage:

```python
from Clone_type_1 import add_numbers, sum_numbers

print(add_numbers(2, 3))
print(sum_numbers(2, 3))
