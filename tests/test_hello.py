from hello import greet


def test_greet_returns_name():
    assert greet("אסתר") == "שלום, אסתר!"


def test_greet_empty_name():
    assert greet("#") == "שלום, !"


