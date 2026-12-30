<!-- hide -->

# 🐍 Code Review at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-code-review-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-code-review-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 8 auto-graded exercises

The agent has finished, the tests pass and the description sounds good. Is it right? Learn to read a change before you accept it, to find the line that proves the problem, and to write a comment that somebody can use.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Read a diff |
| `002-003` | Find tests that check less, code that isn't what the spec says, and things that nobody asked for |
| `004-006` | Find keys and personal data, packages that don't exist, dangerous commands and permissions |
| `007` | Write a comment with its line, its problem, its consequence and its request |
| `008` | Review 10 changes: 8 have a problem and 2 are correct |

- **Difficulty:** intermediate
- **Duration:** about 3 hours
- **Before you start:** you need functions, classes and tests with `pytest`, and to have opened a Pull Request.

You don't need a key: the exercises don't call any model.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-code-review-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-code-review-exercises.git
cd python-code-review-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish), with the changes that you review.
2. `app.py`: the starter code. You write your answer here.
3. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-code-review-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-code-review-exercises/issues/new).
