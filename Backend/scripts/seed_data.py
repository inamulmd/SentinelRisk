import uuid
import pandas as pd
import math
import os

from database.session import SessionLocal
from database.models import RawTransaction,CleanedTransaction,FeatureStoreTransaction
from feature_store.feature_engineering import build_feature_store


from scripts.ingest import seed_raw_transactions
from scripts.clean import clean_raw_transactions
from feature_store.feature_engineering import build_feature_store

# Path to raw CSV

from config import DATA_RAW_PATH

FEATURE_VERSION = "v1"












if __name__ == "__main__":
    #seed_raw_transactions()
    #clean_raw_transactions()
    build_feature_store(max_rows=1_000_000)
    


