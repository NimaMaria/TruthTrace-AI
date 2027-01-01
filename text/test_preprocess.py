from text.preprocess import clean_text


def test_remove_extra_spaces():
    result = clean_text("   TruthTrace     AI    is amazing.   ")
    assert result == "TruthTrace AI is amazing."


def test_remove_html_tags():
    result = clean_text("<p>TruthTrace AI</p> is a project.")
    assert result == "TruthTrace AI is a project."


def test_decode_html_entities():
    result = clean_text("TruthTrace &amp; AI is interesting.")
    assert result == "TruthTrace & AI is interesting."


def test_empty_text():
    result = clean_text("")
    assert result == ""