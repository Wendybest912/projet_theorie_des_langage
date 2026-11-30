"""Types et fonctions communes à tous les modules.

Une règle est un couple (non-terminal, tuple de symboles) :
    S -> Sa   devient  ("S", ("S", "a"))
    S -> E    devient  ("S", ())

Une grammaire est un couple (ensemble de règles, axiome) : (regles, "S")
"""
import string


class EchecTransformation(Exception):
    """La grammaire ne peut pas être mise sous forme récursive droite."""


def est_terminal(symbole):
    # Les terminaux sont en minuscules, les non-terminaux en majuscules.
    return symbole.islower()


def nouveau_nom(utilises):
    """Renvoie une lettre majuscule (sauf E) qui n'est pas dans 'utilises'."""
    for lettre in string.ascii_uppercase:
        if lettre != "E" and lettre not in utilises:
            return lettre
    n = 1
    while f"N{n}" in utilises:
        n += 1
    return f"N{n}"


def formater_regle(regle):
    X, d = regle
    droite = "".join(d) if d else "E"
    return f"{X} -> {droite}"