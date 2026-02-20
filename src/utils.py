import json, math, yaml
from datetime import datetime

def load_config(path="config.yaml"):
    with open(path,"r") as f:
        return yaml.safe_load(f)

def iso_to_dt(ts):
    return datetime.fromisoformat(ts)

def haversine_km(lat1,lon1,lat2,lon2):
    r=6371
    p=math.pi/180
    dlat=(lat2-lat1)*p
    dlon=(lon2-lon1)*p
    a=math.sin(dlat/2)**2+math.cos(lat1*p)*math.cos(lat2*p)*math.sin(dlon/2)**2
    return 2*r*math.asin(math.sqrt(a))

def save_json(obj,path):
    with open(path,"w") as f:
        json.dump(obj,f,indent=2)
