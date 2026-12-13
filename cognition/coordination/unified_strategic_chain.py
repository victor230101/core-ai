from cognition.strategic_memory.semantic_recall import SemanticRecallEngine
from cognition.strategic_memory.strategic_recall import StrategicRecallEngine
from cognition.strategic_memory.strategic_guidance_v2 import StrategicGuidanceV2
from cognition.strategic_memory.plan_ranking_engine import PlanRankingEngine

class UnifiedStrategicChain:

    def __init__(self):

        self.semantic = SemanticRecallEngine()

        self.recall = StrategicRecallEngine()

        self.guidance = StrategicGuidanceV2()

        self.ranking = PlanRankingEngine()

    def run(

        self,

        state

    ):

        goal = state.goal.get(

            "goal",

            ""

        )

        semantic = self.semantic.recall(

            goal

        )

        recall = self.recall.recall(

            goal

        )

        current_plan = []

        if state.plan:

            current_plan = state.plan.get(

                "tasks",

                []

            )

        guidance = self.guidance.guide(

            goal,

            current_plan

        )

        ranking_candidates = []

        if semantic:

            ranking_candidates.append({

                "goal":

                semantic["goal"],

                "best_alignment":

                semantic["memory"][

                    "best_alignment"

                ],

                "best_confidence":

                semantic["memory"][

                    "best_confidence"

                ],

                "count":

                semantic["memory"][

                    "count"

                ],

                "best_plan":

                semantic["memory"][

                    "best_plan"

                ]

            })

        ranked = []

        if ranking_candidates:

            ranked = self.ranking.rank(

                ranking_candidates

            )

        state.strategic_memory = {

            "semantic":
            semantic,

            "recall":
            recall

        }

        state.strategic_guidance = guidance

        state.strategy = {

            "ranking":
            ranked,

            "best":

            ranked[0]

            if ranked else None

        }

        return state
