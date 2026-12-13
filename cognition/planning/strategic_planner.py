from cognition.goals.goal_manager import GoalManager

from cognition.planning.planning_layer import CognitivePlanner

from cognition.strategic_memory.strategic_guidance_v2 import StrategicGuidanceV2

from cognition.planning.multi_plan_generator import MultiPlanGenerator

class StrategicPlanner:

    def __init__(self):

        self.goal_manager = GoalManager()

        self.planner = CognitivePlanner()

        self.guidance = StrategicGuidanceV2()

        self.multi_plan = MultiPlanGenerator()

    def build(

        self,

        conclusion,

        context

    ):

        goal_data = self.goal_manager.create_goal(

            conclusion,

            context

        )

        plan_data = self.planner.create_plan(

            conclusion,

            context

        )

        guided = self.guidance.guide(

            goal_data["goal"],

            plan_data["tasks"]

        )

        plans = self.multi_plan.generate(

            goal_data["goal"]

        )

        ranking = self.multi_plan.simulate(

            context,

            plans["plans"]

        )

        return {

            "goal":

            goal_data,

            "base_plan":

            plan_data,

            "guided_plan":

            guided,

            "strategy_ranking":

            ranking

        }
