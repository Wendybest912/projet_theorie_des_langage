# Contrat commun du projet : comment on représente une grammaire.
#
# Une grammaire est un couple (regles, axiome) :
#   regles : un ensemble de couples (gauche, droite), par exemple ("S", "aS")
#   axiome : toujours "S"
#
# Le mot vide est représenté par une droite vide "" (E dans le sujet).


class EchecTransformation(Exception):
    # Erreur levée quand la grammaire ne peut pas être transformée.
    pass


def est_terminal(symbole):
    # Une minuscule est un terminal, une majuscule est un non-terminal.
    if symbole.islower():
        return True
    return False


def nouveau_nom(utilises):
    # Renvoie une majuscule qui n'est pas dans "utilises".
    # E n'est pas utilisée, car elle désigne le mot vide.
    lettres = "ABCDFGHIJKLMNOPQRSTUVWXYZ"
    for c in lettres:
        if c not in utilises:
            return c

    # Si toutes les lettres sont prises, on prend N1, N2, ...
    i = 1
    while "N" + str(i) in utilises:
        i = i + 1
    return "N" + str(i)


def formater_regle(regle):
    # Transforme ("A", "") en "A -> E" pour l'affichage.
    gauche = regle[0]
    droite = regle[1]
    if droite == "":
        droite = "E"
    return gauche + " -> " + droite