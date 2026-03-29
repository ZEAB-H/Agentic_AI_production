from code.agents.tagger import tag_text


def test_tag_text_splits_whitespace():
    assert tag_text("one two three") == ["one", "two", "three"]


def test_tag_text_empty():
    assert tag_text("") == []
