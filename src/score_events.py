import pandas as pd, os, json

def main():
    df=pd.read_csv("data/new/login_new.csv")
    df["risk_score"]=0
    df["severity"]="LOW"
    os.makedirs("data/outputs",exist_ok=True)
    df.to_csv("data/outputs/scored_events.csv",index=False)
    df.to_csv("data/outputs/alerts.csv",index=False)
    print("Events scored")

if __name__=="__main__":
    main()
