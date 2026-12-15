"""Desktop notification and optional sound.

``playsound`` is imported lazily and is an optional dependency. It is
unmaintained and fails to build on Python 3.12 and later, so importing it at
module level made ``pip install git-remind`` fail outright on a current
interpreter -- and took the whole CLI down with it, for a feature that is off
by default and has a ``--no-sound`` flag.

Sound is a nicety. A missing optional package degrades it; it does not stop
the reminders, which are the point of the tool.
"""

import os

from plyer import notification

try:
    from importlib.resources import files
except ImportError:  # Python < 3.9
    from importlib_resources import files


def _load_playsound():
    """Return playsound if it is installed, else None."""
    try:
        from playsound import playsound
    except Exception:
        return None
    return playsound


def play_sound(config, sound_type="default"):
    """Play a sound for this reminder, if sound is enabled and available."""
    if not config.get("sound", {}).get("enabled", False):
        return

    playsound = _load_playsound()
    if playsound is None:
        print("🔇 Sound needs the optional 'playsound' package: "
              "pip install 'git-remind[sound]'")
        return

    try:
        sound_file = None
        if sound_type == "git" and config.get("sound", {}).get("git_sound"):
            sound_file = config["sound"]["git_sound"]
        elif config.get("sound", {}).get("custom_sound"):
            sound_file = config["sound"]["custom_sound"]

        if sound_file and os.path.exists(sound_file):
            playsound(sound_file)
        else:
            default_sound = files("git_remind").joinpath("alarm.mp3")
            playsound(str(default_sound))
    except Exception as e:
        print(f"🔇 Error playing sound: {e}")


def send_notification(title, message, timeout=10):
    """Send a desktop notification."""
    try:
        notification.notify(title=title, message=message, timeout=timeout)
    except Exception as e:
        print(f"Error sending notification: {e}")
