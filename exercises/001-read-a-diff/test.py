import importlib.util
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
    return " ".join(str(text).split()).strip("\"'`.:").lower()


@pytest.mark.it("FILES should have the names of the files that change")
def test_files():
    files = {str(name).strip() for name in load("FILES")}
    assert files == {"bookings.py", "tests/test_bookings.py"}, "Look at the lines that begin with +++"


@pytest.mark.it("ADDED should count the new lines of the two files")
def test_added():
    assert load("ADDED") == 8, (
        "Count the lines that begin with + in the two files. +++ doesn't count, and an empty + does"
    )


@pytest.mark.it("DELETED should count the deleted lines of the two files")
def test_deleted():
    assert load("DELETED") == 2, "Count the lines that begin with - in the two files. --- doesn't count"


@pytest.mark.it("BEFORE and NOW should have the two messages")
def test_messages():
    assert clean(load("BEFORE")) == "the class is full", "BEFORE is in a line that begins with -"
    now = clean(load("NOW"))
    assert "{" not in now, "In NOW, write the number that the person sees instead of {free}"
    assert now == "there are 2 seats left", "NOW is in a line that begins with +. There are 2 free seats"


@pytest.mark.it("NOT_ASKED should have the condition that nobody asked for")
def test_not_asked():
    condition = clean(load("NOT_ASKED")).removeprefix("if ")
    assert condition.replace(" ", "") == "people<1", (
        "There is a new 'if'. Copy its condition, without 'if' and without ':'"
    )
