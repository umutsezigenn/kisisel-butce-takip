from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

transactions = []
monthly_budget_limit = 20000.0
_next_id = 1


def reset_state(limit: float = 20000.0) -> None:
    global transactions, monthly_budget_limit, _next_id
    transactions = []
    monthly_budget_limit = float(limit)
    _next_id = 1


def add_transaction(tx_type: str, amount: float, category: str, note: str = "") -> dict:
    global _next_id
    tx_type = tx_type.strip().lower()
    if tx_type not in {"income", "expense"}:
        raise ValueError("tx_type must be 'income' or 'expense'")
    if amount <= 0:
        raise ValueError("amount must be greater than 0")
    record = {
        "id": _next_id,
        "type": tx_type,
        "amount": float(amount),
        "category": category.strip() or "Genel",
        "note": note.strip(),
    }
    _next_id += 1
    transactions.append(record)
    return record


def get_summary() -> dict:
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense
    by_category = {}
    for t in transactions:
        if t["type"] == "expense":
            by_category[t["category"]] = by_category.get(t["category"], 0.0) + t["amount"]
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance,
        "budget_limit": monthly_budget_limit,
        "budget_exceeded": total_expense > monthly_budget_limit,
        "expenses_by_category": by_category,
    }

@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "budget-tracker"}), 200


@app.get("/transactions")
def list_transactions():
    return jsonify({"transactions": transactions, "summary": get_summary()}), 200


@app.post("/transactions")
def create_transaction():
    data = request.get_json(force=True) or {}
    try:
        record = add_transaction(
            tx_type=data.get("type", ""),
            amount=data.get("amount", 0),
            category=data.get("category", "Genel"),
            note=data.get("note", ""),
        )
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(record), 201


@app.delete("/transactions/<int:tx_id>")
def delete_transaction(tx_id: int):
    for i, t in enumerate(transactions):
        if t["id"] == tx_id:
            removed = transactions.pop(i)
            return jsonify({"deleted": removed}), 200
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
