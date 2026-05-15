class OptimizationEngine:

    def generate(self, df):

        recommendations = []

        avg_energy = df[
            "energy_consumption"
        ].mean()

        max_energy = df[
            "energy_consumption"
        ].max()

        if max_energy > avg_energy * 1.5:
            recommendations.append(
                "Shift heavy load devices to off-peak hours"
            )

        recommendations.append(
            "Enable automatic device shutdown during idle periods"
        )

        recommendations.append(
            "Reduce HVAC usage during low occupancy"
        )

        return recommendations