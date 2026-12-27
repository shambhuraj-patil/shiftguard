from app.analyzers.python_source import MAX_EVIDENCE_LENGTH, analyze_python_source


def test_detects_dynamic_execution():
    findings = analyze_python_source(
        "result = eval(user_input)",
        "app/example.py",
    )

    assert len(findings) == 1
    assert findings[0].rule_id == "SG-PY-002"
    assert findings[0].severity == "warning"
    assert findings[0].line_number == 1


def test_detects_subprocess_shell_true():
    source = "import subprocess\nsubprocess.run(command, shell=True)"

    findings = analyze_python_source(source, "app/commands.py")

    assert len(findings) == 1
    assert findings[0].rule_id == "SG-PY-003"
    assert findings[0].line_number == 2


def test_detects_subprocess_module_alias():
    source = "import subprocess as sp\nsp.run(command, shell=True)"

    findings = analyze_python_source(source, "app/commands.py")

    assert len(findings) == 1
    assert findings[0].rule_id == "SG-PY-003"


def test_detects_direct_subprocess_import():
    source = "from subprocess import run\nrun(command, shell=True)"

    findings = analyze_python_source(source, "app/commands.py")

    assert len(findings) == 1
    assert findings[0].rule_id == "SG-PY-003"


def test_detects_renamed_subprocess_import():
    source = "from subprocess import run as execute\nexecute(command, shell=True)"

    findings = analyze_python_source(source, "app/commands.py")

    assert len(findings) == 1
    assert findings[0].rule_id == "SG-PY-003"


def test_does_not_flag_subprocess_without_shell_true():
    source = "import subprocess\nsubprocess.run(['ls', '-la'], shell=False)"

    findings = analyze_python_source(source, "app/commands.py")

    assert findings == []


def test_does_not_flag_subprocess_when_shell_is_omitted():
    source = "import subprocess\nsubprocess.run(['ls', '-la'])"

    findings = analyze_python_source(source, "app/commands.py")

    assert findings == []


def test_detects_python_syntax_error_as_analysis_error():
    findings = analyze_python_source(
        "def broken(:",
        "app/broken.py",
    )

    assert len(findings) == 1
    assert findings[0].rule_id == "SG-PY-001"
    assert findings[0].severity == "error"
    assert findings[0].title == "Python analysis failed"


def test_valid_python_without_risks_returns_no_findings():
    source = "def add(a: int, b: int) -> int:\n    return a + b"

    findings = analyze_python_source(source, "app/math_utils.py")

    assert findings == []


def test_finding_contains_source_evidence():
    findings = analyze_python_source(
        "result = eval(user_input)",
        "app/example.py",
    )

    assert findings[0].evidence == "result = eval(user_input)"
    assert findings[0].file_path == "app/example.py"
    assert findings[0].analyzer == "python-ast"


def test_evidence_is_limited_to_maximum_length():
    source = "eval(" + "x" * 300 + ")"

    findings = analyze_python_source(source, "app/example.py")

    assert len(findings) == 1
    assert len(findings[0].evidence) <= MAX_EVIDENCE_LENGTH


def test_finding_serializes_to_dictionary():
    findings = analyze_python_source(
        "eval(user_input)",
        "app/example.py",
    )

    result = findings[0].to_dict()

    assert result["rule_id"] == "SG-PY-002"
    assert result["severity"] == "warning"
    assert result["line_number"] == 1


def test_findings_are_sorted_by_line_number():
    source = "first = eval(value)\nsecond = exec(code)"

    findings = analyze_python_source(source, "app/example.py")

    assert [finding.line_number for finding in findings] == [1, 2]
