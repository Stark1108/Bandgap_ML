"""Now we have features saved as features.pkl. Use it to train some models and compare it.
Use train_test_split method. As evaluation use error metrics R2 score, MAE, RMSE
Linear regressor (baseline), RFR, Gradient boosting, MLP
Let's see and use hyperparameter tuning,
input: elemental properties (features.pkl) without composition, bandgap
output: Bandgap (ev)
Based on the elemental property, bandgap has been predicted
y_train = vector of experimental bandgaps
x_train = vector of elemental properties
x_test = vector of elemental properties for which band gap will be predicted
y_test = vector of experimental bandgaps
pred = predcited bandgaps"""

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).parent.parent
def main():

    df = pd.read_pickle(ROOT/"Data"/"features.pkl")
    y = df["gap expt"]
    x = df.drop(columns=["composition", "gap expt"])

    x_train,x_test, y_train, y_test = train_test_split(x,y,test_size=0.5, random_state=42)

    models = {"Linear Regression":LinearRegression(),
              "Random forest":RandomForestRegressor(n_estimators=100,random_state=42, n_jobs=-1),
              "Gradient Boosting": GradientBoostingRegressor(random_state=42)}
    metrics =[]
    predictions = {}
    for name, model in models.items():
        print (f"Training {name}...")
        model.fit(x_train,y_train)
        pred = model.predict(x_test)
        predictions[name]=pred
        metrics.append(
            {
                "Model": name,
                "R2 score": r2_score(y_test, pred),
                "RMSE": root_mean_squared_error(y_test,pred)
            }
        )
    error_metrics = pd.DataFrame(metrics).round(3)
    print(error_metrics.to_string(index=False))
    error_metrics.to_csv(ROOT/"results"/"Error_metrics_comparison.csv",index=False)

if __name__ == "__main__":
    main()