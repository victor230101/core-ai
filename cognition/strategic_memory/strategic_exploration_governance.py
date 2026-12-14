import random

class StrategicExplorationGovernance:

    def choose(

        self,

        ranking,

        weights=None

    ):

        if not ranking:

            return {

                "selected":

                "balanced"

            }

        total_wins = sum(

            p.get(

                "wins",

                0

            )

            for p in ranking

        )

        scored = []

        for item in ranking:

            wins = item.get(

                "wins",

                0

            )

            share = 0

            if total_wins > 0:

                share = wins / total_wins

            score = item.get(

                "average_score",

                0

            )

            #
            # Anti-monopólio
            #

            dominance_penalty = (

                share * 0.50

            )

            #
            # Bônus de exploração
            #

            exploration_bonus = (

                1 - share

            ) * 0.30

            adjusted_score = (

                score

                -

                dominance_penalty

                +

                exploration_bonus

            )

            scored.append({

                "profile":

                item["profile"],

                "wins":

                wins,

                "share":

                round(

                    share,

                    3

                ),

                "adjusted_score":

                round(

                    adjusted_score,

                    3

                )

            })

        scored.sort(

            key=lambda x:

            x["adjusted_score"],

            reverse=True

        )

        #
        # distribuição governada
        #

        if weights:

            roll = random.random()

            best = weights.get(

                "best_profile",

                0.70

            )

            second = weights.get(

                "second_profile",

                0.20

            )

            if roll < best:

                idx = 0

            elif roll < (

                best

                +

                second

            ):

                idx = min(

                    1,

                    len(scored)-1

                )

            else:

                idx = min(

                    2,

                    len(scored)-1

                )

        else:

            idx = 0

        return {

            "selected":

            scored[idx]["profile"],

            "score":

            scored[idx]["adjusted_score"],

            "ranking":

            scored

        }
