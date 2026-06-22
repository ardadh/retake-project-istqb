import pytest
from rich.emoji import Emoji, NoEmoji


def test_known_emoji_returns_unicode_character():
    emoji = Emoji("smiley")
    assert str(emoji) == "😃"
    assert emoji.name == "smiley"


def test_style_value_is_stored_on_emoji_instance():
    emoji = Emoji("smiley", style="bold")
    assert emoji.style == "bold"


def test_replace_converts_known_emoji_markup():
    text = Emoji.replace("Hello :smiley:!")
    assert text == "Hello 😃!"


def test_replace_leaves_unknown_markup_unchanged():
    text = Emoji.replace("Unknown :not_real_emoji:")
    assert text == "Unknown :not_real_emoji:"


def test_unknown_emoji_raises_noemoji():
    with pytest.raises(NoEmoji):
        Emoji("not_real_emoji")
