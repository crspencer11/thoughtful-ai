# Package Sorting System

A Python function that dispatches packages to the correct handling stack based on size and mass.

## Rules
- **Bulky**: volume ≥ 1,000,000 cm³ or any dimension ≥ 150 cm  
- **Heavy**: mass ≥ 20 kg

| Condition              | Stack     |
|------------------------|-----------|
| Not bulky & not heavy  | STANDARD  |
| Bulky or heavy         | SPECIAL   |
| Bulky and heavy        | REJECTED  |

## Usage
```bash
python sort_packages.py
```

## Run tests with:
```bash
python test_sort_packages.py
```
