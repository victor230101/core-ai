from cognition.strategic_memory.semantic_recall import SemanticRecallEngine
from cognition.strategic_memory.plan_ranking_engine import PlanRankingEngine

class StrategicGuidanceV2:

    def __init__(self):

        self.recall = SemanticRecallEngine()

        self.ranking = PlanRankingEngine()

    def guide(

        self,

        goal,

        current_plan

    ):

        memory = self.recall.recall(
            goal
        )

        if memory is None:

            return {

                "goal":
                goal,

                "used_memory":
                False,

                "recommended_plan":
                current_plan

            }

        if memory["similarity"] < 0.50:

            return {

                "goal":
                goal,

                "used_memory":
                False,

                "recommended_plan":
                current_plan

            }

        candidates = []

        candidates.append({

            "goal":
            memory["goal"],

            "best_alignment":
            memory["memory"]["best_alignment"],

            "best_confidence":
            memory["memory"]["best_confidence"],

            "count":
            memory["memory"]["count"],

            "best_plan":
            memory["memory"]["best_plan"]

        })

        ranked = self.ranking.rank(
            candidates
        )

        best = ranked[0]

        final_plan = []

        for task in best["plan"]:

            if task not in final_plan:

                final_plan.append(task)

        for task in current_plan:

            if task not in final_plan:

                final_plan.append(task)

        return {

            "goal":
            goal,

            "used_memory":
            True,

            "similarity":
            memory["similarity"],

            "selected_score":
            best["score"],

            "recommended_plan":
            final_plan

        }
