Nome = "NVIDIA GeForce RTX 5090"
Versao = 32
Preco = 10871.36
Estoque = True

print( f"Nome{Nome}, Versao{Versao}, Preco{Preco}, Estoque{Estoque}")


pacotes = ["tidyverse","ploty","gtsummary"]
pacotes.append("shiny")
pacotes.remove("ploty")
pacotes.sort()
print(pacotes)

pessoa = {
    "Nome": "Joao",
    "Idade": 21,
    "Instrucao": "Graduação"
}

print(pessoa.get("Idade"))


sistema = {
    "Nome": "Geografia",
    "Vagas": 1,
    "Professor": "Marcia"
}

print(sistema.keys())

print(sistema.values())

print(sistema.get("sala"))


coordenadas =(-7.2332457, -34.8040243)


veiculo = {
    "modelo": "Caminhão Ford CARGO", 
    "ano": 2019, 
    "capacidade_kg": 5.250, 
    "em_operacao": True, 
    "ultima_coordenada": (-7.2332457, -34.8040243)
}

coordenadas2 =(-7.115, -34.863)


veiculo2 = {
    "modelo": "Express Cargo",
    "ano": 2024, 
    "capacidade_kg": 1200.50, 
    "em_operacao": True, 
    "ultima_coordenada": (-7.115, -34.863)
}
frota_aplicativo = [veiculo, veiculo2]
print(frota_aplicativo)
