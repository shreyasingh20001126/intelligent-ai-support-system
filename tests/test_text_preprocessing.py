from src.text_preprocessing import normalise_text, validate_text_column

def test_normalise_text_handles_whitespace_and_case():
    assert normalise_text("  HELLO   World ") == "hello world"

def test_normalise_text_handles_none():
    assert normalise_text(None) == ""

def test_validate_text_column_uses_safe_defaults():
    assert validate_text_column([{"message": "Hi"}, {}], "message") == ["hi", ""]
