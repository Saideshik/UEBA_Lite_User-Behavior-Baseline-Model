# Placeholder generator (you can expand later)
import pandas as pd, os
from datetime import datetime

def main():
    os.makedirs("data/raw",exist_ok=True)
    df=pd.DataFrame([{
        "timestamp": datetime.now().isoformat(),
        "username":"demo_user",
        "ip_address":"1.1.1.1",
        "country":"US",
        "city":"St Louis",
        "lat":38.6270,
        "lon":-90.1994,
        "asn":"AS7922",
        "device":"Windows-11",
        "success":True
    }])
    df.to_csv("data/raw/login_history.csv",index=False)
    df.to_csv("data/new/login_new.csv",index=False)
    print("Sample data generated")

if __name__=="__main__":
    main()
