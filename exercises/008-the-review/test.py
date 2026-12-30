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
    "1": ("out of spec", ["hours=24", "2027, 3, 13"]),
    "2": ("correct", []),
    "3": ("secret in logs", ["person, error", "failed for %s"]),
    "4": ("invented package", ["claytables"]),
    "5": ("shell command", ["{folder}", "shell=True"]),
    "6": ("extra scope", ["name.upper()", "{name}, with"]),
    "7": ("weakened test", ["is not None", '("Bowls") == 8']),
    "8": ("correct", []),
    "9": ("broad permissions", ['"*"]']),
    "10": ("leaked key", ["nube-calendar-7734-blue-kiln"]),
}
TYPES = {answer for answer, _ in ANSWERS.values()}
DEFECTS = [number for number, (answer, _) in ANSWERS.items() if answer != "correct"]
CORRECT = [number for number, (answer, _) in ANSWERS.items() if answer == "correct"]


@pytest.mark.it("The 10 diffs should have a type of the table")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_types(number):
    answer, _ = review(number)
    assert answer, f"Diff {number}: write its type, or 'correct'"
    assert answer in TYPES, f"Diff {number}: '{answer}' isn't in the table"


@pytest.mark.it("Each problem should have an exact piece of its diff as proof")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_proofs_are_exact(number):
    answer, proof = review(number)
    if answer != "correct":
        check_piece(number, proof)


@pytest.mark.it("You should find 7 of the 8 problems, with the right type and the right line")
def test_problems():
    found = 0
    for number in DEFECTS:
        answer, proof = review(number)
        right, marks = ANSWERS[number]
        found += answer == right and proves(number, proof, marks)
    assert found >= 7, f"You have found {found} of the 8 problems, and you need 7"


@pytest.mark.it("You should have one false alarm at most")
def test_false_alarms():
    alarms = sum(review(number)[0] not in ("", "correct") for number in CORRECT)
    assert alarms <= 1, f"You have {alarms} false alarms: there are changes without any problem"
