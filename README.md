# git-remind

A command-line reminder that runs in the background while you code: it nudges
you to take a break, and separately to commit your work.

Published on PyPI as [`git-remind`](https://pypi.org/project/git-remind/).

## Install

```bash
pip install git-remind

# with the optional notification sound
pip install "git-remind[sound]"
```

## Use

```bash
git-remind                      # defaults
git-remind --help               # every option

# nudge every 30 minutes, check git every 2
git-remind --frequency 30 --git-interval 2

# quiet, and git reminders only
git-remind --no-sound --no-doc-reminders
```

`devremind1` still works as an alias, so an existing install does not lose its
command on upgrade.

## What it does

**Break reminders** change with the clock: a different message in the morning,
the afternoon, and the evening, so a reminder at 9am does not read the same as
one at 10pm.

**Git reminders** fire on their own interval, independent of the break ones —
losing an afternoon's work and forgetting to stand up are different problems
and deserve different schedules.

**Delivery** is a desktop notification through `plyer`, which works on Windows,
macOS and Linux, with an optional sound through `playsound`. Urgency is
selectable where the platform honours it.

## Options

| Flag | Effect |
|---|---|
| `--frequency N` | minutes between break reminders |
| `--git-interval N` | minutes between git reminders |
| `--urgency low\|normal\|high` | notification urgency |
| `--sound FILE`, `--git-sound FILE` | custom sounds |
| `--no-sound` | silent notifications |
| `--git-reminders` / `--no-git-reminders` | toggle git nudges |
| `--doc-reminders` / `--no-doc-reminders` | toggle break nudges |
| `--config FILE` | load settings from a file instead of flags |

Anything set in a config file can be overridden on the command line.

## Layout

```
git_remind/
  cli.py            argument parsing and the main loop
  config.py         defaults, and merging config file with flags
  reminders.py      message selection, including time-of-day
  notifications.py  desktop notification and sound
tests/
  test_remind.py
```

## Development

```bash
pip install -e .
python -m pytest tests/
```

## Sound is optional, on purpose

`playsound` is unmaintained and does not build on Python 3.12 or later. While
it was a required dependency, `pip install git-remind` failed outright on a
current interpreter — and because it was imported at the top of
`notifications.py`, a missing copy took the whole CLI down with it.

It is now an optional extra, imported lazily. Without it you get notifications
and a one-line note; the reminders, which are the point, still work.

## What was fixed in 0.1.5

This repository did not build the package it publishes.

- `setup.py` declared `name='devremind1', version='0.1.3'` while PyPI served
  `git-remind 0.1.4`. `pyproject.toml` existed but was **0 bytes**.
- The published wheel installed a command called `devremind1`, not
  `git-remind`, so the name you installed was not the name you ran.
- The module directory is now `git_remind`, matching the distribution. Both
  commands are registered so nobody's install breaks.
- `tests/test_remind.py` imported `devremind1.remind`, a module that has never
  existed here, so the suite could not be collected. There are now 8 tests that
  run.
- `dist/`, both `.egg-info/` directories, `reminder_log.txt`, `__pycache__`
  and a stray `package-lock.json` were committed. They are untracked now.
