from dotenv import load_dotenv
import os
from psycopg import connect

load_dotenv()

db_url = os.getenv("DATABASE_URL")

def transform(data):
    # print(data)
    obj = {}
    obj["id"] = data[0]
    obj["google_id"] = data[1]
    obj["gender"] = data[2]
    obj["age"] = data[3]
    obj["jobe_status"] = data[4]
    obj['family_income'] = data[5]
    obj['education_level'] = data[6]
    obj['food'] = data[7]
    obj['eating_habits'] = data[8]
    obj['info_source'] = data[9]
    obj['choise_paramiters'] = data[10]
    return obj    

def get_data():
    with connect(db_url) as connection:
        data = connection.execute(
            "SELECT * FROM consumer_data"
        ).fetchall()
       
        result = list(map(lambda x: transform(x), data))
        return result
