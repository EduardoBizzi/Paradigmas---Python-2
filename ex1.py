estoque = ["camisa", "calça", "blusa", "jaqueta"]
estoque.append("sapato")
estoque.insert(1,"boné")
if "chapéu" in estoque:
    estoque.remove("chapéu")
else:
    print("Chapéu não está no estoque")
estoque.sort()
print(estoque)