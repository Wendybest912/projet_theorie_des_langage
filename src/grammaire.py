# Contrat commun du projet : comment on represente une grammaire.
#
# Une grammaire est un couple (regles, axiome) :
#   regles : un ensemble de couples (gauche, droite), par exemple ("S", "aS")
#   axiome : toujours "S"
#
# Le mot vide est represente par une droite vide "" (E dans le sujet).


class EchecTransformation(Exception):
    # Erreur levee quand la grammaire ne peut pas etre transformee.
    pass


def est_terminal(symbole):
    # Une minuscule est un terminal, une majuscule est un non-terminal.
    if symbole.islower():
        return True
    return False


def nouveau_nom(utilises):
    # Renvoie une majuscule qui n'est pas dans "utilises".
    # E n'est pas utilisee, car elle designe le mot vide.
    lettres = "ABCDFGHIJKLMNOPQRSTUVWXYZ"
    for c in lettres:
        if c not in utilises:
            return c

    # Si toutes les lettres sont prises, on prend d'autres majuscules Unicode.
    # Un nom doit rester UN SEUL caractere, car une partie droite est une chaine.
    # Les majuscules non latines ne peuvent pas etre dans le fichier d'entree.
    for code in [*range(0x0393, 0x03AA), *range(0x0400, 0x2000)]: #code 0x0393-0x03A9 pour les lettres grecques et 0x0400-0x04FF pour les lettres cyrilliques
        c = chr(code)
        if c.isupper() and c not in utilises:
            return c
    raise EchecTransformation("trop de non-terminaux necessaires")


def formater_regle(regle):
    # Transforme ("A", "") en "A -> E" pour l'affichage.
    gauche = regle[0]
    droite = regle[1]
    if droite == "":
        droite = "E"
    return gauche + " -> " + droite