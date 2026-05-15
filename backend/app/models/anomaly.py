from sklearn.ensemble import IsolationForest


class AnomalyDetector:

    def detect(self, df):

        model = IsolationForest(
            contamination=0.05,
            random_state=42
        )

        df["anomaly"] = model.fit_predict(
            df[["energy_consumption"]]
        )

        anomalies = df[df["anomaly"] == -1]

        return anomalies