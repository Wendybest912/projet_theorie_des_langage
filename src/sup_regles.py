from grammaire import est_terminal
#on supprime les regles unitaires
#donc X->Y par exemple avec Y un seul non terminal 

def est_unitaire(regle):
    droite=regle[1]
    return len(droite) ==1 and not est_terminal(droite)

def chaine_unitaire(regles,x):
    atteints={x}
    a_traiter=[x]
    while a_traiter:
        courant=a_traiter.pop()
        for gauche,droite in regles:
            if gauche == courant and est_unitaire((gauche,droite)):
                if droite not in atteints:
                    atteints.add(droite)
                    a_traiter.append(droite)
    return atteints

def supprimer_unitaires(g):
    regles,axiome = g
    non_terminaux=set()
    for gauche,droite in regles:
        non_terminaux.add(gauche)

    nouvelles=set()
    for x in non_terminaux:
        for y in chaine_unitaire(regles,x):
            for gauche,droite in regles:
                if gauche == y and not est_unitaire((gauche,droite)):
                    nouvelles.add((x,droite))
    return nouvelles,axiome
    