from grammaire import *

def forme_droite(regle_droite):
    if regle_droite == "":
        return True
    non_terminal = []
    for lettre in regle_droite:
        if not est_terminal(lettre):
            non_terminal.append(lettre)
    if len(non_terminal) == 0:
        return True

    return len(non_terminal) == 1 and not est_terminal(regle_droite[-1]) 

def forme_gauche(regle_droite):
    if regle_droite == "":
        return True
    non_terminal = []
    for lettre in regle_droite:
        if not est_terminal(lettre):
            non_terminal.append(lettre)
    if len(non_terminal) == 0:
        return True

    return len(non_terminal) == 1 and not est_terminal(regle_droite[0]) 

def est_lineaire_droite(regles):
    for gauche, droite in regles:
        if not forme_droite(droite):
            return False
    return True


def est_lineaire_gauche(regles):
    for gauche, droite in regles:
        if not forme_gauche(droite):
            return False
    return True

def verifier_forme(regles):
    mauvaise =  []
    for regle in regles:
        if not forme_droite(regle[1]):
            mauvaise.append(formater_regle(regle))
    if mauvaise:
        error_msg = "regles bloquante : \n\n"
        for msg in mauvaise:
            error_msg += msg + "\n"
        raise EchecTransformation(error_msg)


def est_recursif_droite(regles):
    for gauche, droite in regles :
        if droite == "":
            continue
        if len(droite) == 1 and est_terminal(droite):
            continue 
        if len(droite) == 2 and est_terminal(droite[0]) and not est_terminal(droite[1]):
            continue

        return False
    return True 



