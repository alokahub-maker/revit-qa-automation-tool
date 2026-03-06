# Model QA Checker

A Python-based automation tool for validating structural engineering models. Detects common errors in Revit/AutoCAD models and generates QA reports.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run with sample data:
```bash
python main.py
```

Run with custom model:
```bash
python main.py path/to/model.json
```

## Checks Performed

| Check | Description |
|-------|-------------|
| Missing column tags | Detects columns without documentation tags |
| Slab thickness validation | Validates slab thickness against min/max and standard values |
| Duplicate element IDs | Finds duplicate IDs across all elements |
| Missing revision metadata | Ensures drawings have revision information |

## Output

- Console summary
- CSV report with all issues
- Text report with formatted output

## Project Structure

```
model_checker/
  main.py              - Entry point
  rules.json           - Validation rules
  model_parser.py     - Model data parsing
  validator.py        - Validation logic
  report_generator.py - Report output
  sample_model.json   - Example model data
```
