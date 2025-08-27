alunos = ["João", "Maria", "Pedro", "Ana"]
alunos.extend(["Carlos", "Beatriz"])
alunos.sort()
print("Qual aluno você gostaria de remover?")
entrada = input()
if entrada in alunos:
    alunos.remove(entrada)
else:
    print("Esse aluno não existe")
if "Ana" in alunos:
    print(alunos.index("Ana"))
else:
    print("Ana não faz parte dos alunos")
if not alunos:
    print("Nenhum aluno restenate")