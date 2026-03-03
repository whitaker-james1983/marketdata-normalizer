from mdnorm.schema import required_fields


def test_equity_fields():
    assert "settlement_ccy" not in required_fields("equity")


def test_fx_forward_fields():
    fields = required_fields("fx_forward")
    assert "settlement_ccy" in fields
    assert "settlement_date" in fields
