import random

tipo = ["esqueleto","zumbi","lobisomen","slime"]
locais_encontrado = ["lago","pantano","floresta","montanha"]

print("vamos criar nosso monstro")
tipo_monstro = random.choice(tipo)
local_encontrado = random.choice(locais_encontrado)

ficha_monstro = {
    "tipo": tipo,
    "local": local_encontrado,
    "vida": random.randint(10,50),
    "ataque": random.randint(1,10)
}
print("FICHA PRONTA!")
print(f"tipo do monstro:{ficha_monstro['tipo']}")
print(f"local que vive:{ficha_monstro['local']}")
print(f"vida:{ficha_monstro['vida']}")
print(f"ataque:{ficha_monstro['ataque']}")

