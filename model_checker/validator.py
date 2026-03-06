from dataclasses import dataclass
from typing import List
from model_parser import Model, Column, Slab, Sheet


@dataclass
class ValidationError:
    element_type: str
    element_id: str
    check_name: str
    message: str
    severity: str = "ERROR"


@dataclass
class ValidationResult:
    total_errors: int
    total_warnings: int
    errors: List[ValidationError]
    model_name: str


class ModelValidator:
    def __init__(self, rules: dict):
        self.rules = rules
        self.errors: List[ValidationError] = []

    def validate(self, model: Model) -> ValidationResult:
        self.errors = []

        self._check_columns(model.columns)
        self._check_slabs(model.slabs)
        self._check_sheets(model.sheets)
        self._check_duplicate_ids(model)

        errors = [e for e in self.errors if e.severity == "ERROR"]
        warnings = [e for e in self.errors if e.severity == "WARNING"]

        return ValidationResult(
            total_errors=len(errors),
            total_warnings=len(warnings),
            errors=self.errors,
            model_name=model.name
        )

    def _check_columns(self, columns: List[Column]):
        if not self.rules.get('column_tag_required', False):
            return

        for col in columns:
            if not col.tag or col.tag.strip() == '':
                self.errors.append(ValidationError(
                    element_type='Column',
                    element_id=col.id,
                    check_name='missing_tag',
                    message=f"Column at level {col.level} is missing a tag",
                    severity='ERROR'
                ))

    def _check_slabs(self, slabs: List[Slab]):
        min_thickness = self.rules.get('min_slab_thickness', 0)
        max_thickness = self.rules.get('max_slab_thickness', 9999)
        allowed = self.rules.get('allow_slab_thicknesses', [])

        for slab in slabs:
            if slab.thickness < min_thickness:
                self.errors.append(ValidationError(
                    element_type='Slab',
                    element_id=slab.id,
                    check_name='thickness_too_small',
                    message=f"Slab thickness {slab.thickness}mm is below minimum {min_thickness}mm",
                    severity='ERROR'
                ))
            elif slab.thickness > max_thickness:
                self.errors.append(ValidationError(
                    element_type='Slab',
                    element_id=slab.id,
                    check_name='thickness_too_large',
                    message=f"Slab thickness {slab.thickness}mm exceeds maximum {max_thickness}mm",
                    severity='ERROR'
                ))

            if allowed and slab.thickness not in allowed:
                self.errors.append(ValidationError(
                    element_type='Slab',
                    element_id=slab.id,
                    check_name='non_standard_thickness',
                    message=f"Slab thickness {slab.thickness}mm is not in standard thicknesses {allowed}",
                    severity='WARNING'
                ))

    def _check_sheets(self, sheets: List[Sheet]):
        if not self.rules.get('revision_required', False):
            return

        for sheet in sheets:
            if not sheet.revision or sheet.revision.strip() == '':
                self.errors.append(ValidationError(
                    element_type='Sheet',
                    element_id=sheet.id,
                    check_name='missing_revision',
                    message=f"Sheet '{sheet.name}' ({sheet.number}) is missing revision metadata",
                    severity='ERROR'
                ))

    def _check_duplicate_ids(self, model: Model):
        if not self.rules.get('check_duplicate_ids', False):
            return

        all_ids = []
        for col in model.columns:
            all_ids.append(('Column', col.id))
        for slab in model.slabs:
            all_ids.append(('Slab', slab.id))
        for sheet in model.sheets:
            all_ids.append(('Sheet', sheet.id))

        seen = {}
        for elem_type, elem_id in all_ids:
            if elem_id in seen:
                self.errors.append(ValidationError(
                    element_type=elem_type,
                    element_id=elem_id,
                    check_name='duplicate_id',
                    message=f"Duplicate element ID: {elem_id} appears multiple times",
                    severity='ERROR'
                ))
            else:
                seen[elem_id] = elem_type
