class MultiReasoning:

    def evaluate(
        self,
        hypotheses,
        strategies,
        confidence=0.0
    ):

        results = []

        strategy_list = []

        if isinstance(strategies, dict):

            if "strategies" in strategies:
                strategy_list = strategies["strategies"]

            elif "selected" in strategies:
                strategy_list = [
                    strategies["selected"]
                ]

        if len(strategy_list) == 0:

            strategy_list = [{
                "name": "general_reasoning",
                "score": 1
            }]

        for strategy in strategy_list:

            strategy_name = strategy.get(
                "name",
                "general_reasoning"
            )

            base_score = strategy.get(
                "score",
                1
            )

            drift_penalty = strategy.get(
                "drift_penalty",
                0
            )

            contextual_bonus = round(
                confidence * 10,
                2
            )

            context_score = 0

            promotion_bonus = 0

            selected = None

            promoted_versions = {
                "anomaly_reasoning":"anomaly_reasoning_v2",
                "statistical_reasoning":"statistical_reasoning_v2",
                "structural_reasoning":"structural_reasoning_v2"
            }

            for h in hypotheses:

                text = h.lower()

                if (
                    strategy_name == "anomaly_reasoning"
                    and
                    "anomalia" in text
                ):

                    context_score += 12
                    selected = h

                elif (
                    strategy_name == "statistical_reasoning"
                    and
                    (
                        "crescimento" in text
                        or
                        "queda" in text
                        or
                        "aritmetica" in text
                    )
                ):

                    context_score += 12
                    selected = h

                elif (
                    strategy_name == "structural_reasoning"
                    and
                    (
                        "regularidade" in text
                        or
                        "constante" in text
                        or
                        "estrutura" in text
                    )
                ):

                    context_score += 15
                    selected = h

            if selected is None and len(hypotheses) > 0:
                selected = hypotheses[0]

            if strategy_name in promoted_versions:

                promotion_bonus = 0.50

            final_score = round(

                (
                    base_score * 0.40
                )

                +

                (
                    contextual_bonus * 0.20
                )

                +

                (
                    context_score * 0.40
                )

                - drift_penalty + promotion_bonus

            , 2)

            results.append({

                "strategy": strategy_name,

                "base_score": base_score,

                "confidence": confidence,

                "context_score": context_score,

                "final_score": final_score,

                "winner": selected,
                "promotion_bonus": 0,
                "evolution_version": "base"
            })

        results.sort(
            key=lambda r: r["final_score"],
            reverse=True
        )

        winner = results[0]

        runner_up = (
            results[1]
            if len(results) > 1
            else None
        )

        margin = 0

        if runner_up:

            margin = round(
                winner["final_score"]
                -
                runner_up["final_score"],
                2
            )

        confidence_gap = round(
            margin /
            max(
                winner["final_score"],
                1
            ),
            3
        )

        if confidence_gap > 0.15:
            quality = "high"

        elif confidence_gap > 0.05:
            quality = "medium"

        else:
            quality = "low"

        return {

            "results": results,

            "winner": winner,

            "runner_up": runner_up,

            "decision_margin": margin,

            "confidence_gap": confidence_gap,

            "decision_quality": quality
        }


