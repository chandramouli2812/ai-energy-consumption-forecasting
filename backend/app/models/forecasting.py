import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import numpy as np


class EnergyForecaster:

    def __init__(self):
        self.model = LinearRegression()
        self.r2_score = 0.0
        self.rmse = 0.0

    def train(self, df):

        # Convert date column
        df['date'] = pd.to_datetime(df['date'])

        # Create numeric feature
        df['day_number'] = np.arange(len(df))

        X = df[['day_number']]
        y = df['energy_consumption']

        self.model.fit(X, y)

        self.last_day = df['day_number'].iloc[-1]
        self.last_date = df['date'].iloc[-1]
        self.fitted_predictions = self.model.predict(X)
        self.r2_score = float(self.model.score(X, y))
        self.rmse = float(np.sqrt(mean_squared_error(y, self.fitted_predictions)))

    def predict(self, periods=30):

        future_days = np.arange(
            self.last_day + 1,
            self.last_day + periods + 1
        )

        future_X = pd.DataFrame({"day_number": future_days})
        future_dates = pd.date_range(
            start=self.last_date + pd.Timedelta(days=1),
            periods=periods,
            freq='D'
        )

        predictions = self.model.predict(future_X)

        result = []

        for date, pred in zip(future_dates, predictions):
            result.append({
                "ds": date.strftime("%Y-%m-%d"),
                "yhat": round(float(pred), 2)
            })

        return result