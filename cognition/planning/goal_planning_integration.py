from cognition.goals.goal_manager import GoalManager
from cognition.planning.planning_layer import CognitivePlanner

class GoalPlanningIntegration:

    def __init__(self):

        self.goal_manager = GoalManager()

        self.planner = CognitivePlanner()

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

        return {

            "goal":

            goal_data,

            "plan":

            plan_data

        }
