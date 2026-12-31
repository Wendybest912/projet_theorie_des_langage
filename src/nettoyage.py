from grammaire import EchecTransformation, est_terminal, nouveau_nom

def symboles_utilises(regles,axiome):
    #tous les symboles terminaux et non terminaux dans la grammaire
    utilises={axiome}
    for gauche , droite in regles:
        utilises.add(gauche)
        for c in droite:
            utilises.add(c)
    return utilises

def non_terminaux_generateurs(regles):
    #les non_terminaux qui peuvent deriver une chaine de terminaux 
    generateurs=set()
    change=True
    while change:
        change=False
        for gauche,droite in regles:
            if gauche in generateurs:
                continue
            ok = True
            for c in droite:
                if not est_terminal(c) and c not in generateurs:
                    ok=False
            if ok:
                generateurs.add(gauche)
                change=True
    return generateurs

def symboles_accessibles(regles,axiome):
    #les non-terminaux atteignables dapuis l'axiome
    accessibles =  {axiome}
    a_traiter=[axiome]
    while a_traiter:
        x=a_traiter.pop()
        for gauche,droite in regles:
            if gauche == x:
                for c in droite:
                    if not est_terminal(c) and c not in accessibles:
                        accessibles.add(c)
                        a_traiter.append(c)
    return accessibles

def enlever_inutiles(g):
    regles, axiome =g

    #on elimine les non-terminaux non generateurs et les regles qui les utilisent
    generateurs=non_terminaux_generateurs(regles)
    if axiome not in generateurs:
        return set(),axiome
    regles1=set()
    for gauche,droite in regles:
        if gauche not in generateurs:
            continue
        ok = True
        for c in droite:
            if not est_terminal(c) and c not in generateurs:
                ok = False
        if ok:
            regles1.add((gauche,droite))
    #on elimine ensuite les symboles inaccessibles depuis S
    accessibles = symboles_accessibles(regles1,axiome)
    regles2=set()
    for gauche,droite in regles1:
        if gauche in accessibles:
            regles2.add((gauche,droite))
    return regles2,axiome


def decouper(g):
    regles,axiome=g
    utilises=symboles_utilises(regles,axiome)
    nouvelles=set()

    for gauche,droite in sorted(regles):
        if droite !="" and not est_terminal(droite[-1]):
            suite=droite[-1]
            lettres = droite[:-1]
        else:
            suite=""
            lettres=droite
        for c in lettres:
            if not est_terminal(c):
                raise EchecTransformation ("decouper:un non terminal n est pas a la fin de la regle ")
        if len(lettres)<=1:
            nouvelles.add((gauche,droite))
            continue
        courant=gauche
        for i in range(len(lettres)-1):
            nom=nouveau_nom(utilises)
            utilises.add(nom)
            nouvelles.add((courant,lettres[i]+nom))
            courant=nom
        nouvelles.add((courant,lettres[-1]+suite))
    return nouvelles,axiome
            