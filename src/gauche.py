# gauche.py
# Niveau 2 : transformer une grammaire linéaire à gauche en grammaire linéaire à droite.
from grammaire import est_terminal, nouveau_nom, EchecTransformation
from nettoyage import symboles_utilises
from analyse import forme_gauche


def gauche_vers_droite(g):
    regles, axiome = g

    for gauche, droite in regles:
        if not forme_gauche(droite):
            raise EchecTransformation("la règle n'est pas linéaire à gauche")

    nouveau = nouveau_nom(symboles_utilises(regles, axiome))

    def renomme(x):
        if x == axiome:
            return nouveau
        return x

    nouvelles = set()
    for gauche, droite in regles:
        if droite != "" and not est_terminal(droite[0]):
            y = droite[0]
            w = droite[1:]
            nouvelles.add((renomme(y), w + renomme(gauche)))
        else:
            nouvelles.add((axiome, droite + renomme(gauche)))

    nouvelles.add((nouveau, ""))
    return nouvelles, axiome