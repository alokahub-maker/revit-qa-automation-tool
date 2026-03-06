import csv
from datetime import datetime
from pathlib import Path
from typing import List
from validator import ValidationResult, ValidationError

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.units import inch
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False


class ReportGenerator:
    def __init__(self):
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    def generate_csv(self, result: ValidationResult, output_path: str = None):
        if output_path is None:
            output_path = f"qa_report_{result.model_name}_{self.timestamp}.csv"

        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Element Type', 'Element ID', 'Check', 'Message', 'Severity'])

            for error in result.errors:
                writer.writerow([
                    error.element_type,
                    error.element_id,
                    error.check_name,
                    error.message,
                    error.severity
                ])

        return output_path

    def generate_text_report(self, result: ValidationResult, output_path: str = None):
        if output_path is None:
            output_path = f"qa_report_{result.model_name}_{self.timestamp}.txt"

        lines = []
        lines.append("=" * 60)
        lines.append("MODEL QA REPORT")
        lines.append("=" * 60)
        lines.append(f"Model: {result.model_name}")
        lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("")

        lines.append(f"Total Errors: {result.total_errors}")
        lines.append(f"Total Warnings: {result.total_warnings}")
        lines.append("")

        if not result.errors:
            lines.append("No issues found. Model passes QA checks.")
        else:
            lines.append("-" * 60)
            lines.append("ISSUES FOUND")
            lines.append("-" * 60)

            columns = [e for e in result.errors if e.element_type == 'Column']
            slabs = [e for e in result.errors if e.element_type == 'Slab']
            sheets = [e for e in result.errors if e.element_type == 'Sheet']

            if columns:
                lines.append(f"\nColumns ({len(columns)} issues):")
                for e in columns:
                    lines.append(f"  - [{e.severity}] {e.element_id}: {e.message}")

            if slabs:
                lines.append(f"\nSlabs ({len(slabs)} issues):")
                for e in slabs:
                    lines.append(f"  - [{e.severity}] {e.element_id}: {e.message}")

            if sheets:
                lines.append(f"\nSheets ({len(sheets)} issues):")
                for e in sheets:
                    lines.append(f"  - [{e.severity}] {e.element_id}: {e.message}")

        lines.append("")
        lines.append("=" * 60)
        lines.append("END OF REPORT")
        lines.append("=" * 60)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))

        return output_path

    def generate_pdf(self, result: ValidationResult, output_path: str = None) -> str:
        if not PDF_AVAILABLE:
            print("PDF generation requires reportlab. Install with: pip install reportlab")
            return None

        if output_path is None:
            output_path = f"qa_report_{result.model_name}_{self.timestamp}.pdf"

        doc = SimpleDocTemplate(output_path, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=72)
        styles = getSampleStyleSheet()
        elements = []

        title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontSize=18, spaceAfter=20)
        heading_style = ParagraphStyle('Heading', parent=styles['Heading2'], fontSize=14, spaceBefore=20, spaceAfter=10)
        normal_style = styles['Normal']

        elements.append(Paragraph("MODEL QA REPORT", title_style))
        elements.append(Paragraph(f"<b>Model:</b> {result.model_name}", normal_style))
        elements.append(Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", normal_style))
        elements.append(Spacer(1, 20))

        elements.append(Paragraph(f"<b>Total Errors:</b> {result.total_errors} | <b>Warnings:</b> {result.total_warnings}", normal_style))
        elements.append(Spacer(1, 20))

        if not result.errors:
            elements.append(Paragraph("No issues found. Model passes QA checks.", normal_style))
        else:
            elements.append(Paragraph("ISSUES FOUND", heading_style))

            columns = [e for e in result.errors if e.element_type == 'Column']
            slabs = [e for e in result.errors if e.element_type == 'Slab']
            sheets = [e for e in result.errors if e.element_type == 'Sheet']

            if columns:
                elements.append(Paragraph(f"Columns ({len(columns)} issues)", heading_style))
                data = [['ID', 'Check', 'Message', 'Severity']]
                for e in columns:
                    data.append([e.element_id, e.check_name, e.message[:50] + '...' if len(e.message) > 50 else e.message, e.severity])
                t = Table(data, colWidths=[60, 100, 250, 60])
                t.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ]))
                elements.append(t)
                elements.append(Spacer(1, 15))

            if slabs:
                elements.append(Paragraph(f"Slabs ({len(slabs)} issues)", heading_style))
                data = [['ID', 'Check', 'Message', 'Severity']]
                for e in slabs:
                    data.append([e.element_id, e.check_name, e.message[:50] + '...' if len(e.message) > 50 else e.message, e.severity])
                t = Table(data, colWidths=[60, 100, 250, 60])
                t.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ]))
                elements.append(t)
                elements.append(Spacer(1, 15))

            if sheets:
                elements.append(Paragraph(f"Sheets ({len(sheets)} issues)", heading_style))
                data = [['ID', 'Check', 'Message', 'Severity']]
                for e in sheets:
                    data.append([e.element_id, e.check_name, e.message[:50] + '...' if len(e.message) > 50 else e.message, e.severity])
                t = Table(data, colWidths=[60, 100, 250, 60])
                t.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ]))
                elements.append(t)

        doc.build(elements)
        return output_path

    def generate_console_output(self, result: ValidationResult):
        print("\n" + "=" * 50)
        print("MODEL QA REPORT")
        print("=" * 50)
        print(f"Model: {result.model_name}")
        print(f"Errors: {result.total_errors} | Warnings: {result.total_warnings}")
        print()

        if result.errors:
            for error in result.errors:
                print(f"[{error.severity}] {error.element_type} {error.element_id}")
                print(f"   {error.message}")
        else:
            print("No issues found. Model passes QA checks.")

        print("=" * 50 + "\n")
