# Pour les règles avec plusieurs non-terminaux, comme S -> AB.
# 1) retourner_gauche : enlève la récursivité à gauche (méthode du cours, Greibach).
# 2) coller_morceaux : c'est la CONCATÉNATION de deux automates vue en cours, faite directement sur la grammaire (un non-terminal = un état).
# Idée : quand A a terminé, au lieu de s'arrêter, il passe au début de B.
#
#   S -> AB              S -> aA | aB
#   A -> aA | a    ==>   A -> aA | aB     (A -> a est devenu A -> aB)
#   B -> bB | b          B -> bB | b
from grammaire import est_terminal, nouveau_nom, EchecTransformation
from nettoyage import symboles_utilises, symboles_accessibles


def retourner_gauche(g):
    # Méthode du cours (forme de Greibach) pour enlever la récursivité à gauche.
    regles, axiome = g
    utilises = symboles_utilises(regles, axiome)
    nouvelles = set(regles)
    deja_vus = []       # les non-terminaux déjà traités, dans l'ordre
    for x in sorted({gauche for gauche, droite in regles}):

        # ÉTAPE 1, récursivité cachée : B -> Cb et C -> Bc.
        # Dans C -> Bc, on remplace B par ses règles : C -> Cbc
        for y in deja_vus:
            if x not in symboles_accessibles(regles, y):
                continue                # y ne ramène pas à x : rien à faire
            for gauche, droite in sorted(nouvelles):
                if gauche == x and droite.startswith(y):
                    nouvelles.remove((x, droite))
                    for g2, d2 in sorted(nouvelles):
                        if g2 == y:
                            nouvelles.add((x, d2 + droite[1:]))
        nouvelles.discard((x, x))       # x -> x ne sert à rien
        deja_vus.append(x)

        # ÉTAPE 2, récursivité directe (formule du cours) :
        #   A -> Aa | b   devient   A -> b | bZ   et   Z -> a | aZ
        recursives = [d for g2, d in sorted(nouvelles) if g2 == x and d.startswith(x)]
        if not recursives:
            continue
        autres = [d for g2, d in sorted(nouvelles) if g2 == x and not d.startswith(x)]
        z = nouveau_nom(utilises)
        utilises.add(z)
        for droite in recursives:
            nouvelles.remove((x, droite))
            nouvelles.add((z, droite[1:]))
            nouvelles.add((z, droite[1:] + z))
        for droite in autres:
            nouvelles.add((x, droite + z))
    return nouvelles, axiome


def verifier_collage(regles):
    # Un non-terminal qui "revient en arrière" doit être à la FIN de la règle.
    # A -> aA : permis.   S -> aSb : interdit (il y a encore b après S).
    for gauche, droite in regles:
        for c in droite[:-1]:   # tous les symboles sauf le dernier
            if not est_terminal(c) and gauche in symboles_accessibles(regles, c):
                raise EchecTransformation("règle impossible à coller : " + gauche + " -> " + droite)


def coller_morceaux(g):
    regles, axiome = retourner_gauche(g)   # d'abord : tout mettre vers la droite
    verifier_collage(regles)
    utilises = symboles_utilises(regles, axiome)
    nouvelles = set()
    copies = {}   # copies[(A, B)] : le non-terminal qui veut dire "A puis B"

    def creer():
        nom = nouveau_nom(utilises)
        utilises.add(nom)
        return nom

    def copier(x, suite):
        # Fabrique une copie de x qui, au lieu de s'arrêter, continue vers "suite".
        if (x, suite) in copies:        # déjà fabriquée : A -> aA retombe ici
            return copies[(x, suite)]
        copie = creer()
        copies[(x, suite)] = copie

        for gauche, droite in sorted(regles):
            if gauche != x:
                continue
            apres = suite
            for c in reversed(droite):  # on lit la règle de droite à gauche
                if est_terminal(c):     # une lettre : "lire c puis apres"
                    nom = creer()
                    nouvelles.add((nom, c + apres))
                    apres = nom
                else:                   # un non-terminal : "c puis apres"
                    apres = copier(c, apres)
            nouvelles.add((copie, apres))
        return copie

    fin = creer()
    nouvelles.add((fin, ""))            # tout à la fin : plus rien à lire
    depart = copier(axiome, fin)
    nouvelles.add((axiome, depart))     # les règles X -> Y sont supprimées par main.py
    return nouvelles, axiome