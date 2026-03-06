import json
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Any, Optional


@dataclass
class Column:
    id: str
    tag: Optional[str]
    level: str
    height: float


@dataclass
class Slab:
    id: str
    thickness: float
    level: str
    area: float


@dataclass
class Sheet:
    id: str
    name: str
    number: str
    revision: Optional[str]


@dataclass
class Model:
    name: str
    project_code: str
    columns: List[Column]
    slabs: List[Slab]
    sheets: List[Sheet]


class ModelParser:
    def __init__(self, rules_path: str = None):
        if rules_path is None:
            rules_path = Path(__file__).parent / "rules.json"
        with open(rules_path, 'r') as f:
            self.rules = json.load(f)

    def load_model(self, model_path: str) -> Model:
        with open(model_path, 'r') as f:
            data = json.load(f)

        columns = [Column(**c) for c in data.get('columns', [])]
        slabs = [Slab(**s) for s in data.get('slabs', [])]
        sheets = [Sheet(**sh) for sh in data.get('sheets', [])]

        return Model(
            name=data.get('name', 'Unnamed Model'),
            project_code=data.get('project_code', 'N/A'),
            columns=columns,
            slabs=slabs,
            sheets=sheets
        )

    def load_from_dict(self, data: Dict[str, Any]) -> Model:
        columns = [Column(**c) for c in data.get('columns', [])]
        slabs = [Slab(**s) for s in data.get('slabs', [])]
        sheets = [Sheet(**sh) for sh in data.get('sheets', [])]

        return Model(
            name=data.get('name', 'Unnamed Model'),
            project_code=data.get('project_code', 'N/A'),
            columns=columns,
            slabs=slabs,
            sheets=sheets
        )
