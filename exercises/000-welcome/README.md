# `000` Welcome to Code Review

We are very excited to have you here! 🎉

**Taller Nube** is a pottery workshop. It has 8 wheels, two ovens and a waiting list. Its booking program is maintained by Irene, with the help of an agent.

Last month the agent finished a task in three minutes. All the tests passed, so Irene accepted it. On Saturday, 11 people arrived for 8 wheels. The agent had changed the test too: instead of "8 seats at most", it checked "there are seats".

The agent hadn't hidden anything. It was in the diff, on line 14. Nobody had read it.

Here you'll read changes like that one, before they arrive at the workshop.

## The eight problems

Changes written by an agent often look good: they have clear names, tests and a polite description. That's why it helps to know **what** you're looking for. You'll use this table in all the exercises:

| Type | What has happened |
| ---- | ----------------- |
| `weakened test` | A test checks less than before, so it passes |
| `out of spec` | The code does something different from what the spec says |
| `extra scope` | The change does something that nobody asked for |
| `leaked key` | A key is written in a file of the repository |
| `secret in logs` | A key or the data of a person is written in the log or on the screen |
| `invented package` | It uses a package that doesn't exist |
| `shell command` | A text that a person writes becomes part of a command |
| `broad permissions` | Somebody, or the agent, can do more than they need |

And there is a ninth answer: `correct`. A review that finds problems everywhere doesn't help either.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Read a diff |
| `002-003` | Compare the change with the tests and with the spec |
| `004-006` | Find problems of security: secrets, packages, commands and permissions |
| `007` | Write a comment that somebody can use |
| `008` | Review 10 changes on your own |

## How to work on each exercise

1. Read the instructions and the diffs, which are here, in the instructions.
2. Write your answer in `app.py`.
3. Click **Run** to execute it.
4. Click **Test** and iterate until every test passes.

For each diff you'll write two things: the **type** of problem, and the **proof**, an exact piece of the line that shows it. Without the line, a review is only an opinion.

You don't need a key, and the tests don't use the Internet. The code of the diffs isn't in your folder: you don't have to run it, only to read it.

Review it yourself first. That's what you're practicing! Then you can ask the agent about something that you don't understand. For example: `What does shell=True do in Python? Don't tell me if this diff is right.`

Click **Next →** in the top right corner when you are ready.
