from backend.core.security import sanitize_filename


def test_sanitize_filename_removes_bad_chars():
    name = "../evil/..\\..\\passwd.txt"
    cleaned = sanitize_filename(name)
    assert ".." not in cleaned
    assert "/" not in cleaned
    assert "\\" not in cleaned
    assert len(cleaned) > 0


def test_sanitize_filename_limits_length():
    long = "a" * 500
    cleaned = sanitize_filename(long)
    assert len(cleaned) <= 200
