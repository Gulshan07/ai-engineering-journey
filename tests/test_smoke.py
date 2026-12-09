from ai_engineering_journey import __version__, hello


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_hello_default() -> None:
    assert hello() == "Hello, world! Welcome to the AI engineering journey."


def test_hello_name() -> None:
    assert "Gulshan" in hello("Gulshan")
