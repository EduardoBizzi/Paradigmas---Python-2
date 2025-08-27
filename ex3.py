alunos = ["João", "Maria", "Pedro", "Ana", "Carlos", "Beatriz"]
vogais = "AEIOUaeiouã"
for aluno in alunos:
    contador = 0
    for letra in aluno:
        if letra in vogais:
            contador += 1
    print(f"{aluno} → {contador} vogais")