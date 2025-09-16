tempoExperiencia = 3

def checar_experiencia(tempoExperiencia):
    if tempoExperiencia < 2:
        print("Nível de conhecimento júnior")
    elif 2 <= tempoExperiencia < 5:
        print("Nível de conhecimento pleno")
    else:
        print("Nível de conhecimento sênior")
checar_experiencia(tempoExperiencia)