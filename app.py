from flask import Flask, request
import pandas as pd
import pickle


app = Flask(__name__)


with open("model.pkl", "rb") as f:
    read_rf = pickle.load(f)


@app.route("/", methods=["GET"])
def hola():
    return "Todo OK"

@app.route("/predict", methods=["GET"])
def predict():
    age = request.args.get("age", None)
    sex = request.args.get("sex", None)
    clase = request.args.get("clase", None)

    if age is None or not age.isnumeric() or int(age) < 0 or int(age) > 200:
        return "Pon una edad real, por favor"
    
    if sex is None or not sex.isnumeric() or int(sex) < 0 or int(sex) > 1:
        return "Pon un sexo biológico real, por favor"
    
    if clase is None or not clase.isnumeric():
        return "Pon una clase, por favor"

    survived = "Sobrevivió" if (read_rf.predict([[clase, sex, age]])[0]) else "Palmó"

    return f"""Para la persona con
    age {age},
    sexo {sex} y
    clase {clase},
    la predicción es de: {survived}"""


def main():
    app.run(debug=True)


if __name__ == "__main__":
    main()