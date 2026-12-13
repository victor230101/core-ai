from goals.goals import Goals
from config.identity import Identity
from knowledge.knowledge import Knowledge
from planner.planner import Planner

class Brain:

    def __init__(self):

        self.goals = Goals()

        self.identity = Identity()

        self.knowledge = Knowledge()

        self.planner = Planner()

    def think(self, message, memories):

        texto = message.lower()

        intent = "desconhecida"

        if "criar" in texto:

            intent = "criacao"

        elif "aprender" in texto:

            intent = "aprendizado"

        elif "problema" in texto:

            intent = "suporte"

        plano = self.planner.create_plan(intent)

        resposta = f'''
CoreAI analisou sua solicitação.

Intenção identificada: {intent}

Plano sugerido:
'''

        for passo in plano:

            resposta += f'\n- {passo}'

        return resposta
