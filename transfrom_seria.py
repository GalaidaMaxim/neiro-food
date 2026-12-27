
import pandas as pd
from io import StringIO
import json

def fixer(data):
    data = json.loads(data)
    obj = {}
    for voc in data:
        obj = {**obj, **voc}
    return obj

def unpack_param(seria, param, asJSON = False):
    seria2 = pd.read_json(StringIO(seria[param]), lines=True).iloc[0]
    
    if asJSON:
        seria2 = pd.Series(fixer(seria[param]))
    seria = seria.drop(param)
    names = seria2.index
    seria = pd.concat([seria, seria2], axis=0)
    return [seria, names.to_list()]
import tensorflow as tf
food_names = None

def transform_seria(data):
    global food_names
    seria = pd.Series(data)
    [seria, names] = unpack_param(seria, "food")
    food_names = names
    [seria, names] = unpack_param(seria, "eating_habits", asJSON=True)
    [seria, names] = unpack_param(seria, "info_source", asJSON=True)
    [seria, names] = unpack_param(seria, "choise_paramiters", asJSON=True)
    
    
    
    return seria

  
def get_food_names():
    print(food_names)
    return food_names