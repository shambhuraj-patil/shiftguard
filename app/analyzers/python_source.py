import ast

from app.domain.findings import Finding, Severity

ANALYZER_NAME = "python-ast"
MAX_EVIDENCE_LENGTH = 240

SUBPROCESS_METHODS = {
    "run",
    "Popen",
    "call",
    "check_call",
    "check_output",
}


class PythonRiskVisitor(ast.NodeVisitor):
    def __init__(self, source: str, file_path: str) -> None:
        self.source_lines = source.splitlines()
        self.file_path = file_path
        self.findings: list[Finding] = []
        self.subprocess_modules = {"subprocess"}
        self.subprocess_functions: set[str] = set()

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            if alias.name == "subprocess":
                self.subprocess_modules.add(alias.asname or alias.name)

        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        if node.module == "subprocess":
            for alias in node.names:
                if alias.name in SUBPROCESS_METHODS:
                    self.subprocess_functions.add(alias.asname or alias.name)

        self.generic_visit(node)

    def _add_finding(
        self,
        node: ast.AST,
        rule_id: str,
        severity: Severity,
        title: str,
        message: str,
    ) -> None:
        line_number = getattr(node, "lineno", 1)

        evidence = ""
        if 1 <= line_number <= len(self.source_lines):
            evidence = self.source_lines[line_number - 1].strip()

        self.findings.append(
            Finding(
                rule_id=rule_id,
                severity=severity,
                title=title,
                message=message,
                file_path=self.file_path,
                line_number=line_number,
                evidence=evidence[:MAX_EVIDENCE_LENGTH],
                analyzer=ANALYZER_NAME,
            )
        )

    def _is_subprocess_call(self, node: ast.Call) -> bool:
        if isinstance(node.func, ast.Name):
            return node.func.id in self.subprocess_functions

        if isinstance(node.func, ast.Attribute):
            return (
                isinstance(node.func.value, ast.Name)
                and node.func.value.id in self.subprocess_modules
                and node.func.attr in SUBPROCESS_METHODS
            )

        return False

    def visit_Call(self, node: ast.Call) -> None:
        if isinstance(node.func, ast.Name) and node.func.id in {"eval", "exec"}:
            self._add_finding(
                node=node,
                rule_id="SG-PY-002",
                severity="warning",
                title="Dynamic code execution",
                message=(
                    f"Use of {node.func.id}() introduces dynamic code execution. "
                    "Review the input source and execution context."
                ),
            )

        if self._is_subprocess_call(node):
            uses_shell = any(
                keyword.arg == "shell"
                and isinstance(keyword.value, ast.Constant)
                and keyword.value.value is True
                for keyword in node.keywords
            )

            if uses_shell:
                self._add_finding(
                    node=node,
                    rule_id="SG-PY-003",
                    severity="warning",
                    title="Subprocess execution with shell=True",
                    message=(
                        "This subprocess call enables shell interpretation. "
                        "Review command construction and input handling."
                    ),
                )

        self.generic_visit(node)


def analyze_python_source(
    source: str,
    file_path: str,
) -> list[Finding]:
    try:
        syntax_tree = ast.parse(source, filename=file_path)
    except SyntaxError as error:
        line_number = error.lineno or 1
        source_lines = source.splitlines()

        evidence = ""
        if 1 <= line_number <= len(source_lines):
            evidence = source_lines[line_number - 1].strip()

        return [
            Finding(
                rule_id="SG-PY-001",
                severity="error",
                title="Python analysis failed",
                message=f"Unable to parse Python source: {error.msg}",
                file_path=file_path,
                line_number=line_number,
                evidence=evidence[:MAX_EVIDENCE_LENGTH],
                analyzer=ANALYZER_NAME,
            )
        ]

    visitor = PythonRiskVisitor(source, file_path)
    visitor.visit(syntax_tree)

    return sorted(
        visitor.findings,
        key=lambda finding: (finding.line_number, finding.rule_id),
    )
