from scripts.estimate_tokens import estimate_tokens


def test_estimate_empty_text() -> None:
    assert estimate_tokens("") == 0


def test_estimate_chinese_text() -> None:
    assert estimate_tokens("这是一个用于测试 MiMo Agent 的项目。") > 0


def test_estimate_english_text() -> None:
    assert estimate_tokens("This is a simple MiMo Agent test project.") > 0
