import pandas as pd

def predict_poverty(model, input_df):
    df = pd.get_dummies(input_df)
    all_cols = model.feature_names_in_
    for col in all_cols:
        if col not in df:
            df[col] = 0
    df = df[all_cols]
    prob = model.predict_proba(df)[0][1]
    risk = "High" if prob > 0.7 else "Medium" if prob > 0.4 else "Low"
    return prob, risk
