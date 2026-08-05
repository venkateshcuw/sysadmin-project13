from bot.assistant import ask, pick_doc, read_docs


def test_docs_are_present():
    assert len(read_docs()) >= 5


def test_password_doc_is_selected():
    doc = pick_doc("Where should staff start a password reset?")
    assert doc["file"] == "password_help.txt"


def test_gradebook_answer_is_grounded():
    result = ask("Are shared gradebook passwords allowed?")
    assert "not allowed" in result["answer"].lower()


def test_chromebook_doc_is_selected():
    result = ask("When does the media center give a loaner Chromebook?")
    assert result["doc"] == "chromebook.txt"
