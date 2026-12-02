from grammaire import est_terminal,nouveau_nom
from nettoyage import symboles_utilises

#on supprime les epsilon-regles 

def variables_nullables(regles):
    nullables=set()
    change =True
    while change:
        change=False
        for gauche, droite in regles:
            if gauche in nullables:
                continue
            ok = True
            for c in droite:
                if est_terminal(c) or c not in nullables:
                    ok= False
            if ok:
                nullables.add(gauche)
                change=True
    return nullables

def variantes(droite,nullables):
    resultat={""}
    for c in droite:
        nouveau=set()
        for v in resultat:
            nouveau.add(v+c)
            if c in nullables:
                nouveau.add(v)
        resultat=nouveau
    return resultat

def supprimer_epsilon(g):
    regles,axiome=g
    nullables=variables_nullables(regles)
    nouvelles=set()
    for gauche,droite in regles:
        for v in variantes(droite,nullables):
            if v !="":
                nouvelles.add((gauche,v))
    if axiome in nullables:
        S_a_droite=False
        for gauche, droite in nouvelles:
            if axiome in droite :
                S_a_droite=True
        if S_a_droite:
            utilises = symboles_utilises(nouvelles,axiome)
            N=nouveau_nom(utilises)
            renommees=set()
            for gauche,droite in nouvelles:
                if gauche == axiome:
                    gauche=N
                renommees.add((gauche,droite.replace(axiome,N)))
            nouvelles=set(renommees)
            for gauche,droite in renommees:
                if gauche ==N:
                    nouvelles.add((axiome,droite))
        nouvelles.add((axiome,""))
    return nouvelles,axiome
