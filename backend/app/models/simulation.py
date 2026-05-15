class SimulationEngine:

    def simulate(
        self,
        current_consumption: float,
        reduction_percent
    ):

        saved = current_consumption * (
            reduction_percent / 100
        )

        optimized = current_consumption - saved

        return {
            "current_consumption": current_consumption,
            "optimized_consumption": optimized,
            "energy_saved": saved,
            "reduction_percent": reduction_percent
        }