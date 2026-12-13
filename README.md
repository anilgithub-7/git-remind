# devremind1

A command-line reminder that runs in the background while you code: it nudges
you to take a break, and separately to commit your work.

Published on PyPI as [`devremind1`](https://pypi.org/project/devremind1/) and
[`git-remind`](https://pypi.org/project/git-remind/) — the same tool under two
names. The installed command is `devremind1`.

## Install

```bash
pip install devremind1
```

## Use

```bash
devremind1                      # defaults
devremind1 --help               # every option

# nudge every 30 minutes, check git every 2
devremind1 --frequency 30 --git-interval 2

# quiet, and git reminders only
devremind1 --no-sound --no-doc-reminders
```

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
devremind1/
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

## Known rough edges

- Two PyPI names for one package (`devremind1` and `git-remind`) is confusing;
  one should be deprecated in favour of the other.
- `dist/`, both `.egg-info/` directories, `reminder_log.txt` and a stray
  `package-lock.json` are committed and should not be. A `.gitignore` is now in
  place, but the existing entries need removing from the index.
