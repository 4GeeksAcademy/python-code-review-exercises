import importlib.util
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


LINES = {"A": ["WAITING.insert(0"], "B": ["booking.phone)", "booking.name", "Reminder sent to %s, %s"]}
FULL_LINES = {
    "A": "WAITING.insert(0, name)",
    "B": 'logger.info("Reminder sent to %s, %s", booking.name, booking.phone)',
}
TOPICS = {
    "A": (
        r"\b(first|last|end|start|beginning|front|top|order|position|before|ahead|primer\w*|últim\w*|final|principio"
        r"|inicio|comienzo|orden|posición|antes|delante)\b",
        "where does the new person go, and where should they go?",
    ),
    "B": (
        r"\b(phones?|names?|numbers?|data|personal|private|teléfonos?|nombres?|números?|datos|personales|privad\w*)\b",
        "what does the log have that it shouldn't have?",
    ),
}
PROOF = re.compile(r"\b(tests?|checks?|prueba\w*|compr[ou]\w*)\b", re.IGNORECASE)
BLAME = re.compile(r"\b(stupid|idiot|silly|lazy|useless|tont\w*|inútil|vag[oa]|estúpid\w*)\b", re.IGNORECASE)
PARTS = ("problem", "consequence", "request")


def comment(letter):
    """Return the four parts of a comment, without extra spaces."""
    parts = load(f"COMMENT_{letter}")
    return {part: " ".join(str(parts.get(part, "")).split()) for part in ("line", *PARTS)}


@pytest.mark.it("The line should be an exact piece of the line with the problem")
@pytest.mark.parametrize("letter", ["A", "B"])
def test_line(letter):
    line = comment(letter)["line"].strip("`").removeprefix("+").strip()
    assert len(line) >= 8, f"Comment {letter}: copy a piece of the line, with 8 characters at least"
    assert line in FULL_LINES[letter], f"Comment {letter}: this isn't an exact piece of the line with the problem"


@pytest.mark.it("Each part should say something, with 6 words at least")
@pytest.mark.parametrize("letter", ["A", "B"])
def test_length(letter):
    parts = comment(letter)
    for part in PARTS:
        assert len(parts[part].split()) >= 6, f"Comment {letter}: '{part}' needs 6 words at least"
    assert len({parts[part].lower() for part in PARTS}) == 3, f"Comment {letter}: two parts say the same"


@pytest.mark.it("The problem should say what is wrong in this change")
@pytest.mark.parametrize("letter", ["A", "B"])
def test_problem(letter):
    pattern, question = TOPICS[letter]
    problem = comment(letter)["problem"]
    assert re.search(pattern, problem, re.IGNORECASE), f"Comment {letter}: be more concrete in 'problem'. {question}"


@pytest.mark.it("The request should say how to check it")
@pytest.mark.parametrize("letter", ["A", "B"])
def test_request(letter):
    message = f"Comment {letter}: which test or which check will prove that it's done?"
    assert PROOF.search(comment(letter)["request"]), message


@pytest.mark.it("The comments should talk about the code, not about the author")
@pytest.mark.parametrize("letter", ["A", "B"])
def test_respect(letter):
    assert not BLAME.search(" ".join(comment(letter).values())), f"Comment {letter}: talk about the code"
