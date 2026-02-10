import math

def compute_transaction_features(tx: dict) -> dict:
    return {
        "amount_log": math.log1p(tx["amount"]),
        "is_cash_out": int(tx["transaction_type"] == "CASH_OUT"),
        "is_transfer": int(tx["transaction_type"] == "TRANSFER"),
        "balance_delta_orig": tx["oldbalance_org"] - tx["newbalance_org"],
        "balance_delta_dest": tx["newbalance_dest"] - tx["oldbalance_dest"],
        "transaction_type_encoded": (
            1 if tx["transaction_type"] == "CASH_OUT"
            else 2 if tx["transaction_type"] == "TRANSFER"
            else 0
        ),
    }
