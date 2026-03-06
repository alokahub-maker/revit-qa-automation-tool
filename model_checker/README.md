# Revit QA Automation Tool

> Automated quality assurance for structural engineering models

A production-ready Python tool that validates Revit/AutoCAD structural models for common errors—saving hours of manual checking and preventing costly on-site mistakes.

## Why This Matters

Every structural model contains hundreds of elements. Manual QA is:
- **Slow** — hours per model
- **Inconsistent** — depends on individual attention
- **Error-prone** — easy to miss issues

This tool automates the repetitive checks so engineers focus on complex problems.

---

## Problem We Solve

| Before | After |
|--------|-------|
| Manual tag verification | Auto-detect missing tags |
| Guess slab thickness | Validate against standards |
| Search for duplicates | Instant duplicate detection |
| Track revisions manually | Auto-verify metadata |

---

## Features

- **Column Tag Validation** — Detect undocumented elements
- **Slab Thickness Checks** — Min/max/standard validation
- **Duplicate ID Detection** — Prevent modeling conflicts
- **Revision Metadata Check** — Ensure drawing completeness
- **Multi-Format Reports** — Console, CSV, TXT, PDF

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/revit-qa-automation-tool.git
cd revit-qa-automation-tool
pip install -r requirements.txt
```

---

## Quick Start

```bash
# Run with sample model
python main.py

# Run with your own model
python main.py path/to/your_model.json
```

---

## Demo

### Sample Output

```
==================================================
MODEL QA REPORT
==================================================
Model: Project Alpha - Structural Model
Errors: 6 | Warnings: 3

[ERROR] Column C003
   Column at level L1 is missing a tag
[ERROR] Column C005
   Column at level L2 is missing a tag
[ERROR] Slab S004
   Slab thickness 100mm is below minimum 150mm
[WARNING] Slab S006
   Slab thickness 450mm is not in standard thicknesses [150, 200, 250, 300, 350, 400]
[WARNING] Slab S007
   Slab thickness 180mm is not in standard thicknesses [150, 200, 250, 300, 350, 400]
[ERROR] Sheet SH004
   Sheet 'Roof Plan' (S-104) is missing revision metadata
[ERROR] Sheet SH005
   Sheet 'Foundation Plan' (S-100) is missing revision metadata
[ERROR] Column C001
   Duplicate element ID: C001 appears multiple times
==================================================

CSV report saved to: qa_report_Project Alpha_20260306_074522.csv
Text report saved to: qa_report_Project Alpha_20260306_074522.txt
PDF report saved to: qa_report_Project Alpha_20260306_074522.pdf
```

### Generated PDF Report

The tool generates professional PDF reports suitable for sharing with project teams.

---

## Configuration

Edit `rules.json` to customize validation:

```json
{
  "column_tag_required": true,
  "min_slab_thickness": 150,
  "max_slab_thickness": 500,
  "check_duplicate_ids": true,
  "revision_required": true,
  "allow_slab_thicknesses": [150, 200, 250, 300, 350, 400]
}
```

---

## Input Format

Your model data should be JSON:

```json
{
  "name": "Project Name",
  "project_code": "PRJ-001",
  "columns": [
    {"id": "C001", "tag": "C-A1", "level": "L1", "height": 3000}
  ],
  "slabs": [
    {"id": "S001", "thickness": 200, "level": "L1", "area": 120.5}
  ],
  "sheets": [
    {"id": "SH001", "name": "Ground Floor", "number": "S-101", "revision": "Rev 1"}
  ]
}
```

---

## Project Structure

```
model_checker/
├── main.py              # Entry point
├── rules.json           # Validation rules (customizable)
├── model_parser.py      # Parse model data
├── validator.py        # Validation logic
├── report_generator.py # Generate reports (CSV/TXT/PDF)
├── sample_model.json   # Example data
└── requirements.txt    # Dependencies
```

---

## Skills Demonstrated

| Skill | Demonstrated |
|-------|-------------|
| Automation thinking | Rule-based validation system |
| Python development | Clean, modular code |
| QA systems | Error classification, severity levels |
| Documentation | Professional reports |
| Workflow improvement | Replaces manual processes |

---

## Future Enhancements

- [ ] Revit API integration for direct model access
- [ ] Excel report format
- [ ] Web dashboard
- [ ] Email report automation
- [ ] Custom rule engine

---

## License

MIT License

---

## Contact

Built for engineering automation portfolios.
