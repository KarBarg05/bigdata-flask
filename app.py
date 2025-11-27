from flask import Flask, request
import pandas as pd
import pickle
from sqlalchemy import create_engine


app = Flask(__name__)


churro = "postgresql://my_postgres_q2zj_user:seJ9XB8if7IxLlvJtoFUyf6uvGV6enFF@dpg-d4k3b4fgi27c73cgdd4g-a.frankfurt-postgres.render.com/my_postgres_q2zj"
engine = create_engine(churro)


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

    message = ""

    if age is None or not age.isnumeric() or int(age) < 0 or int(age) > 200:
        message =+ "Pon una edad real, por favor\n"
    
    elif sex is None or not sex.isnumeric() or int(sex) < 0 or int(sex) > 1:
        message =+ "Pon un sexo biológico real, por favor\n"
    
    elif clase is None or not clase.isnumeric():
        message =+ "Pon una clase válida, por favor"

    else:
        survived = "Sobrevivió" if (read_rf.predict([[clase, sex, age]])[0]) else "Palmó"
        
        message =+ f"""Para la persona con
                    age {age},
                    sexo {sex} y
                    clase {clase},
                    la predicción es de: {survived}"""
        
        
        df = pd.DataFrame({
            "clase":[clase],
            "sex":[sex],
            "age":[age],
            "prediction":[survived]
        })

        df.to_sql("predictions", con=engine, if_exists="replace", index=None)

    return message


def main():
    app.run(debug=True)


if __name__ == "__main__":
    main()