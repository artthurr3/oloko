import os
# print("Diretório atual:")
# print(os.getcwd()) 

# os.mkdir("projetos")
# print("Pasta criada!")

# arquivos = os.listdir()
# for item in arquivos:
#     print(item)
# for i in range(1):
#     nome = f".txt"
#     with open(nome, "w") as arq:
#         arq.write("Conteúdo gerado por Python\n")
#     print(f"{nome} criado")
# os.rename("ciencias.txt", "historia.txt"): 
# if os.path.exists("historia.txt"):
#     os.remove("português.txt")
#     print("Arquivo apagado")
# else:
#     print("Arquivo não encontrado")
arquivos = os.listdir("projetos")
for item in arquivos:
    print(item)
