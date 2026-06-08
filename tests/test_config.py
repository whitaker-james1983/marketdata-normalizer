from mdnorm.config import redact_secrets


def test_redaction_masks_secret_keys():
    cfg = {
        "feed": "apex",
        "api_key": "mdn_live_abc123",
        "webhook_token": "tok_xyz",
        "role_arn": "arn:aws:iam::058264092984:role/mdnorm-deploy",
    }
    redacted = redact_secrets(cfg)
    assert redacted["api_key"] == "***"
    assert redacted["webhook_token"] == "***"
    assert redacted["feed"] == "apex"
    assert redacted["role_arn"] == "arn:aws:iam::058264092984:role/mdnorm-deploy"
    assert cfg["api_key"] == "mdn_live_abc123"  # input not mutated
