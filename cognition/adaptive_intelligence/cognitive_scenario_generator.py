import random


class CognitiveScenarioGenerator:

    def __init__(self):

        self.templates = [

            {
                "context": "has_anomaly",
                "goal": "Investigar anomalia",
                "expected_strategy": "anomaly_reasoning",
                "anomaly": True,
                "growth": False,
                "structure": False
            },

            {
                "context": "growth_pattern",
                "goal": "Validar crescimento",
                "expected_strategy": "statistical_reasoning",
                "anomaly": False,
                "growth": True,
                "structure": False
            },

            {
                "context": "constant_sequence",
                "goal": "Analisar estrutura",
                "expected_strategy": "structural_reasoning",
                "anomaly": False,
                "growth": False,
                "structure": True
            },

            {
                "context": "mixed_growth_anomaly",
                "goal": "Crescimento com anomalia",
                "expected_strategy": "ensemble",
                "anomaly": True,
                "growth": True,
                "structure": False
            },

            {
                "context": "mixed_structure_anomaly",
                "goal": "Estrutura e anomalia",
                "expected_strategy": "ensemble",
                "anomaly": True,
                "growth": False,
                "structure": True
            },

            {
                "context": "ambiguous_case",
                "goal": "Resolver ambiguidade",
                "expected_strategy": "metacognition",
                "anomaly": False,
                "growth": False,
                "structure": False
            },

            {
                "context": "chaotic",
                "goal": "Entender sistema caótico",
                "expected_strategy": "ensemble",
                "anomaly": True,
                "growth": True,
                "structure": True
            },

            {
                "context": "low_information",
                "goal": "Tomar decisão com poucos dados",
                "expected_strategy": "metacognition",
                "anomaly": False,
                "growth": False,
                "structure": False
            }
        ]

    def generate(
        self,
        count=100
    ):

        scenarios = []

        for _ in range(count):

            base = random.choice(
                self.templates
            )

            scenario = dict(base)

            scenario["difficulty"] = round(
                random.uniform(0.10, 1.00),
                3
            )

            scenario["ambiguity"] = round(
                random.uniform(0.00, 1.00),
                3
            )

            scenario["noise"] = round(
                random.uniform(0.00, 1.00),
                3
            )

            scenario["drift_probability"] = round(
                random.uniform(0.00, 1.00),
                3
            )

            scenarios.append(
                scenario
            )

        return scenarios
