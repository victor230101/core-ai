from cognition.perception.perception import Perception
from cognition.patterns.patterns import PatternEngine
from cognition.strategy.strategy import StrategyEngine
from cognition.strategy.competition import StrategyCompetition
from cognition.strategy.strategy_memory import StrategyMemory

from cognition.hypothesis.hypothesis import HypothesisEngine
from cognition.reasoning.reasoning import ReasoningEngine
from cognition.contradiction.contradiction import ContradictionEngine
from cognition.self_correction.self_correction import SelfCorrectionEngine
from cognition.reevaluation.reevaluation import ReEvaluationEngine
from cognition.feedback.feedback import FeedbackEngine

from cognition.learning.cognitive_log import CognitiveLog
from cognition.learning.stats import CognitiveStats

class CoreAI:

    def __init__(self):

        self.perception = Perception()

        self.patterns = PatternEngine()

        self.strategy = StrategyEngine()

        self.competition = (
            StrategyCompetition()
        )

        self.memory = (
            StrategyMemory()
        )

        self.hypothesis = (
            HypothesisEngine()
        )

        self.reasoning = (
            ReasoningEngine()
        )

        self.contradiction = (
            ContradictionEngine()
        )

        self.self_correction = (
            SelfCorrectionEngine()
        )

        self.reevaluation = (
            ReEvaluationEngine()
        )

        self.feedback = (
            FeedbackEngine()
        )

        self.log = (
            CognitiveLog()
        )

        self.stats = (
            CognitiveStats()
        )

    def analyze(self,data):

        perception = self.perception.observe(
            data
        )

        pattern = self.patterns.detect(
            perception
        )

        strategy_data = self.strategy.choose(
            pattern
        )

        competition = (

            self.competition.compete(

                strategy_data[
                    "strategies"
                ]

            )

        )

        selected = {

            "selected":

            competition[
                "winner"
            ]

        }

        hypotheses = (

            self.hypothesis.generate(
                pattern
            )

        )

        reasoning = (

            self.reasoning.evaluate(

                hypotheses,

                pattern,

                selected

            )

        )

        winner = reasoning[
            "winner"
        ]

        contradiction = (

            self.contradiction.evaluate(
                winner,
                pattern
            )

        )

        correction = (

            self.self_correction.improve(

                winner,

                pattern,

                selected

            )

        )

        original_score = winner[
            "final_score"
        ]

        improved_score = (

            self.reevaluation.evaluate(

                correction,

                pattern,

                original_score

            )

        )

        gain = round(

            max(

                improved_score -

                original_score,

                0

            ),

            2

        )

        accepted = gain > 0

        self.memory.update(

            competition[
                "winner"
            ][
                "name"
            ],

            gain,

            accepted

        )

        if accepted:

            winner_data = {

                "hypothesis":

                correction[
                    "improved_hypothesis"
                ],

                "source":
                "improved",

                "score":
                improved_score

            }

        else:

            winner_data = {

                "hypothesis":

                winner[
                    "hypothesis"
                ],

                "source":
                "original",

                "score":
                original_score

            }

        result = {

            "version":
            "1.0-PRO",

            "strategy_competition":
            competition,

            "strategy_winner":

            competition[
                "winner"
            ],

            "winner":
            winner_data,

            "gain":
            gain,

            "accepted":
            accepted,

            "reasoning":
            reasoning,

            "contradiction":
            contradiction,

            "self_correction":
            correction,

            "stats":
            self.stats.generate()

        }

        self.log.save(result)

        return result
