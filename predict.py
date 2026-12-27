import tensorflow
from db import get_data
from transfrom_seria import transform_seria, get_food_names
import pandas as pd

data = get_data()

data_frame = pd.DataFrame([transform_seria(item) for item in data])
data_frame = data_frame.astype({"family_income": "int"})


foodNames = get_food_names()

# x = data_frame.drop(columns=foodNames)
# x = x.drop(columns=["google_id"])
# x = x.drop(columns=['fruts', 'meat', 'shugar', 'fat', 'zerno', 'protein',
#        'water', 'int', 'superfood', 'place', 'doctor', 'site', 'tv', 'frends',
#        'social', 'otherSource', 'contains', 'price', 'saling_place',
#        'advertising', 'popularity', 'marking', 'id'])


def predictMy(data):
    x = pd.DataFrame([data])

    print(x)
    
    model = tensorflow.keras.models.load_model("./food_model.keras")
    first_row = x.iloc[[0]]
    prediction = model.predict(first_row.to_numpy())
    items = {}
    for (index, item) in enumerate(foodNames):
       items[item] = f'{int(prediction[0][index] * 100)}'

    return items




# ['gender', 'age', 'jobe_status', 'family_income', 'education_level']