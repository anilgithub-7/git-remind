"""Tests for git_remind.

The previous test file imported ``devremind1.remind``, a module that has never
existed in this package, so the suite could not even be collected.
"""

from git_remind.cli import remind_every
from git_remind.config import load_config
from git_remind.reminders import get_developer_reminder, get_time_based_message


def test_remind_every_is_callable():
    assert callable(remind_every)


def test_time_based_message_is_non_empty_text():
    message = get_time_based_message({})
    assert isinstance(message, str)
    assert message.strip()


def test_time_based_message_honours_configured_text():
    config = {"messages": {"morning": "M", "afternoon": "A",
                           "evening": "E", "default": "D"}}
    assert get_time_based_message(config) in {"M", "A", "E", "D"}


def test_urgency_is_prefixed_to_the_message():
    config = {"messages": {"default": "x", "morning": "x", "afternoon": "x",
                           "evening": "x"},
              "general": {"urgency": "high"}}
    assert get_time_based_message(config).startswith("[HIGH]")


def test_developer_reminder_is_none_when_nothing_is_enabled():
    """Returning None is how the caller knows to send nothing at all."""
    assert get_developer_reminder({}) is None


def test_developer_reminder_returns_the_git_message_when_enabled():
    config = {"developer": {"git_reminders": True, "git_message": "commit!"}}
    assert get_developer_reminder(config) == "commit!"


def test_config_loads_without_a_file():
    config = load_config()
    assert isinstance(config, dict)


def test_notifications_import_without_playsound():
    """playsound is optional; importing the module must not require it."""
    import git_remind.notifications as n
    assert callable(n.send_notification)
    assert callable(n.play_sound)
