import random

raca = ["humanos","elfo","anão","gnomo","orc"]
classes = ["mago","Guerreiro","arqueiro","assasino","barbaro"]

nome_inicio = ["anne","zoky","locky","sammy","spring"]
nome_fim = ["thor","safra","sunny","sky","meg","jake"]

print("BEM VINDO A FORJA DOS HEROIS")
print("estamos criando um novo aventureiro")

raca_heroi = random.choice(raca)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nome_inicio)}{random.choice(nome_fim)}"

#mochila
itens = ["comida","picareta","arma","remedio","poção"]
mochila_heroi = []

for _ in range(3):
  item = mochila_heroi.append(random.choice(itens))

ficha_final = {
    "nome": nome_heroi,
    "raca": raca_heroi,
    "classe": classe_heroi,
    "força": random.randint(3,18),
    "inteligencia": random.randint(3,18),
    "destreza": random.randint(3,18),
    "carisma": random.randint(3,18),
    "mochila": mochila_heroi
}

print("FICHA PRONTA!")
print(f"nome: {ficha_final['nome']}")
print(f"raça: {ficha_final['raca']}")
print(f"classe: {ficha_final['classe']}")
print(f"força {ficha_final['força']}")
print(f"inteligencia {ficha_final['inteligencia']}")
print(f"destreza {ficha_final['destreza']}")
print(f"carisma {ficha_final['carisma']}")
print(f"mochila {ficha_final['mochila']}")
