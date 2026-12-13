from memory.memory import Memory
from brain.brain import Brain

memory = Memory()

brain = Brain()

while True:

    pergunta = input('Voce: ')

    if pergunta.lower() == 'sair':

        break

    historico = memory.get_all()

    resposta = brain.think(
        pergunta,
        historico
    )

    print(resposta)

    memory.save(pergunta)

print('CoreAI encerrado.')
