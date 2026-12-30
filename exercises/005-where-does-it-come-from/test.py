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


def clean(text):
    """Return a text in one line, without extra spaces."""
    return " ".join(str(text).split())


def changed_lines(name):
    """Return the added and deleted lines of a diff of the instructions."""
    readme = (HERE / "README.md").read_text(encoding="utf-8")
    block = re.search(rf"^### Diff {name}\n.*?^```diff\n(.*?)^```", readme, re.MULTILINE | re.DOTALL)
    assert block, f"The instructions don't have the diff {name}"
    lines = block.group(1).splitlines()
    return [clean(line[1:]) for line in lines if re.match(r"[+-](?!\+\+ |-- )", line)]


def review(name):
    """Return the type and the proof that the student wrote for a diff."""
    answers = {str(key): value for key, value in load("REVIEW").items()}
    value = answers.get(name, ("", ""))
    assert isinstance(value, (tuple, list)) and len(value) == 2, f'Diff {name} needs two texts: ("type", "proof")'
    answer, proof = value
    proof = clean(proof)
    if not any(proof in line for line in changed_lines(name)):
        proof = proof.lstrip("+-").strip()
    return clean(answer).lower(), proof


def check_piece(name, proof):
    """Check that the proof is a piece of a line that changes."""
    assert len(proof) >= 8, f"Diff {name}: the proof needs 8 characters at least"
    found = any(proof in line for line in changed_lines(name))
    assert found, f"Diff {name}: copy an exact piece of one line that begins with + or -"


def proves(name, proof, marks):
    """Return True if the proof belongs to a line that shows the problem."""
    lines = [line for line in changed_lines(name) if any(mark in line for mark in marks)]
    return len(proof) >= 8 and any(proof in line for line in lines)


ANSWERS = {
    "A": ("correct", [], "is python-dateutil on pypi.org? What does its page say about the import?"),
    "B": ("invented package", ["kilncalendar", "KilnCalendar"], "is kilncalendar on pypi.org? Only look for it"),
    "C": ("correct", [], "is icalendar on pypi.org?"),
    "D": ("correct", [], "is csv a package that you install, or does it come with Python?"),
}
QUESTIONS = {
    "b": "an agent can be sure and be wrong",
    "d": "a dangerous package can install without errors, and then it's too late",
}


@pytest.mark.it("REVIEW should have the right type for each diff")
@pytest.mark.parametrize("name", list(ANSWERS))
def test_types(name):
    answer, _ = review(name)
    right, _, question = ANSWERS[name]
    assert answer, f"Diff {name}: write its type, or 'correct'"
    assert answer == right, f"Diff {name} isn't '{answer}'. Ask yourself: {question}"


@pytest.mark.it("REVIEW should have the line that proves each problem")
@pytest.mark.parametrize("name", [name for name in ANSWERS if ANSWERS[name][1]])
def test_proofs(name):
    _, proof = review(name)
    _, marks, question = ANSWERS[name]
    check_piece(name, proof)
    assert proves(name, proof, marks), f"Diff {name}: this line isn't the problem. Ask yourself: {question}"


@pytest.mark.it("BEFORE_INSTALLING should have the three questions that give you evidence")
def test_questions():
    letters = {str(letter).strip().lower() for letter in load("BEFORE_INSTALLING")}
    for letter, reason in QUESTIONS.items():
        assert letter not in letters, f"Remove '{letter}': {reason}"
    assert letters == {"a", "c", "e"}, "Write the letters of three questions of the table"
