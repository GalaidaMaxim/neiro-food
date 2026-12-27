from db import get_data
import pandas as pd
from transfrom_seria import transform_seria, get_food_names
from io import StringIO
from sklearn.model_selection import train_test_split
import tensorflow


data = get_data()

data_frame = pd.DataFrame([transform_seria(item) for item in data])
data_frame = data_frame.astype({"family_income": "int"})
# data_frame.to_csv("./data.csv")

y = data_frame[get_food_names()]
x = data_frame.drop(columns=get_food_names())
x = data_frame.drop(columns=["google_id"])

x = x.astype("float32")
y = y.astype("float32")


y = y.to_numpy()
x = x.to_numpy()
X_train, X_test, Y_train, Y_test = train_test_split(x, y, test_size= 0.2, random_state= 42)

model = tensorflow.keras.Sequential([
    tensorflow.keras.Input(shape=(X_train.shape[1],)),
    tensorflow.keras.layers.Dense(64, activation="relu"),
    tensorflow.keras.layers.Dense(32, activation="relu"),
    tensorflow.keras.layers.Dense(Y_train.shape[1], activation="sigmoid")
])

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["binary_accuracy"]
)

history = model.fit(X_train, Y_train, epochs=70, batch_size=8,
    validation_data=(X_test, Y_test))

model.summary()
results = model.evaluate(X_test, Y_test, return_dict=True)
print(results)