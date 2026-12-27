from dataclasses import asdict, dataclass
from typing import Literal

Severity = Literal["info", "warning", "high", "error"]


@dataclass(frozen=True, slots=True)
class Finding:
    rule_id: str
    severity: Severity
    title: str
    message: str
    file_path: str
    line_number: int
    evidence: str
    analyzer: str = "python-ast"

    def to_dict(self) -> dict[str, str | int]:
        return asdict(self)
