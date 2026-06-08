from mdnorm.diag import SUPPORT_REF, crash_hint


def test_crash_hint_points_at_config():
    hint = crash_hint()
    assert "~/.config/mdnorm/config.yml" in hint
    assert "auto-redacted" in hint
    assert SUPPORT_REF in hint
