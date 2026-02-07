from ml.inference import predict

dummy_features = {
    "amount_log": 16.5,
    "is_cash_out": 1,
    "is_transfer": 1,
    "balance_delta_orig": 300000,
    "balance_delta_dest": 300000,
    "transaction_type_encoded": 2,
}

result = predict(dummy_features)
print(result)
