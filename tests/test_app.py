from src.app import add_transaction, app, get_summary, reset_state


def test_add_income_and_expense_summary():
    reset_state(limit=5000.0)
    add_transaction("income", 10000, "Maas", "Aylik gelir")
    add_transaction("expense", 3000, "Market", "Haftalik alisveris")
    summary = get_summary()
    assert summary["total_income"] == 10000.0
    assert summary["total_expense"] == 3000.0
    assert summary["balance"] == 7000.0
    assert summary["budget_exceeded"] is False


def test_budget_limit_exceeded_flag():
    reset_state(limit=5000.0)
    add_transaction("expense", 6000, "Kira", "Subat")
    summary = get_summary()
    assert summary["budget_exceeded"] is True
    assert summary["expenses_by_category"]["Kira"] == 6000.0


def test_health_endpoint():
    reset_state(limit=5000.0)
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"
