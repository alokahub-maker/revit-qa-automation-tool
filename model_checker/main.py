import json
import sys
from pathlib import Path

from model_parser import ModelParser
from validator import ModelValidator
from report_generator import ReportGenerator


def load_rules():
    rules_path = Path(__file__).parent / "rules.json"
    with open(rules_path, 'r') as f:
        return json.load(f)


def load_sample_model():
    return {
        "name": "Project Alpha - Structural Model",
        "project_code": "PA-2024-001",
        "columns": [
            {"id": "C001", "tag": "C-A1", "level": "L1", "height": 3000},
            {"id": "C002", "tag": "C-B1", "level": "L1", "height": 3000},
            {"id": "C003", "tag": "", "level": "L1", "height": 3000},
            {"id": "C004", "tag": "C-D1", "level": "L2", "height": 3200},
            {"id": "C005", "tag": None, "level": "L2", "height": 3200},
            {"id": "C001", "tag": "C-A1", "level": "L1", "height": 3000},
        ],
        "slabs": [
            {"id": "S001", "thickness": 200, "level": "L1", "area": 120.5},
            {"id": "S002", "thickness": 150, "level": "L1", "area": 98.2},
            {"id": "S003", "thickness": 300, "level": "L2", "area": 115.0},
            {"id": "S004", "thickness": 100, "level": "L1", "area": 45.0},
            {"id": "S005", "thickness": 250, "level": "L3", "area": 110.5},
            {"id": "S006", "thickness": 450, "level": "L3", "area": 75.0},
            {"id": "S007", "thickness": 180, "level": "L2", "area": 92.3},
        ],
        "sheets": [
            {"id": "SH001", "name": "Ground Floor Plan", "number": "S-101", "revision": "Rev 1"},
            {"id": "SH002", "name": "First Floor Plan", "number": "S-102", "revision": "Rev 2"},
            {"id": "SH003", "name": "Second Floor Plan", "number": "S-103", "revision": "Rev 2"},
            {"id": "SH004", "name": "Roof Plan", "number": "S-104", "revision": None},
            {"id": "SH005", "name": "Foundation Plan", "number": "S-100", "revision": ""},
        ]
    }


def main():
    print("=" * 50)
    print("MODEL QA CHECKER")
    print("=" * 50)

    rules = load_rules()
    parser = ModelParser()

    if len(sys.argv) > 1:
        model_path = sys.argv[1]
        print(f"\nLoading model from: {model_path}")
        model = parser.load_model(model_path)
    else:
        print("\nUsing sample model data...")
        sample_data = load_sample_model()
        model = parser.load_from_dict(sample_data)

    print(f"Model: {model.name}")
    print(f"Columns: {len(model.columns)}, Slabs: {len(model.slabs)}, Sheets: {len(model.sheets)}")

    validator = ModelValidator(rules)
    result = validator.validate(model)

    reporter = ReportGenerator()

    reporter.generate_console_output(result)

    csv_path = reporter.generate_csv(result)
    print(f"CSV report saved to: {csv_path}")

    txt_path = reporter.generate_text_report(result)
    print(f"Text report saved to: {txt_path}")

    pdf_path = reporter.generate_pdf(result)
    if pdf_path:
        print(f"PDF report saved to: {pdf_path}")

    return result.total_errors


if __name__ == "__main__":
    exit_code = main()
    sys.exit(min(exit_code, 1))
