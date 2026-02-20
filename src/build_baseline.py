import pandas as pd, os
from src.utils import save_json

def main():
    df=pd.read_csv("data/raw/login_history.csv")
    baseline={}
    for user,g in df.groupby("username"):
        baseline[user]={
            "hour_mean":10,
            "hour_std":1,
            "countries":{g.iloc[0]["country"]:1.0},
            "cities":{g.iloc[0]["city"]:1.0},
            "devices":{g.iloc[0]["device"]:1.0}
        }
    os.makedirs("data/outputs",exist_ok=True)
    save_json(baseline,"data/outputs/user_baseline.json")
    print("Baseline built")

if __name__=="__main__":
    main()
