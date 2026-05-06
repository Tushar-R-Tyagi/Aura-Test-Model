def load_csv_as_dicts(path):
    import pandas as pd
    return pd.read_csv(path).to_dict(orient="records")