import pickle
import pandas as pd

model = pickle.load(open("app/model.pkl", "rb"))
if hasattr(model, "feature_names_in_"):
    print("Feature names in model:", model.feature_names_in_)
else:
    print("Model does not store feature names.")
