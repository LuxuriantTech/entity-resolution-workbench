from decimal import localcontext

from entity_resolution_workbench.normalization import NormalizedRecord, normalize_record


def test_price_fingerprint_preserves_cents_under_low_precision() -> None:
    def product(price: str) -> NormalizedRecord:
        return normalize_record({"source_id": "a", "name": "milk", "price": price})

    original = product("1234.51")
    with localcontext() as context:
        context.prec = 4
        first = product("1234.51")
        second = product("1234.52")
        assert first.fingerprint == original.fingerprint
        assert first.as_payload()["price"] == "1234.51"
        assert first.fingerprint != second.fingerprint
        assert product("1200.00").fingerprint == product("1200").fingerprint
        assert product("0.00").as_payload()["price"] == "0"
