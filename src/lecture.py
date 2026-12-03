"""Lecture de la grammaire et des mots."""


def analyser_grammaire(lignes):
    # Renvoie (regles, axiome).
    # Une règle est un couple (gauche, droite), la droite est une chaîne.
    # Le mot vide est représenté par "".
    regles = set()
    numero = 0
    for ligne in lignes:
        numero = numero + 1
        texte = ligne.replace(" ", "").replace("\t", "").replace("\n", "")
        if texte == "":
            continue  # ligne vide : on l'ignore

        if texte.count("->") != 1:
            raise ValueError("ligne " + str(numero) + " : il faut exactement une flèche '->'")

        gauche, droite = texte.split("->")

        # La partie gauche doit être une seule majuscule (et pas E)
        if len(gauche) != 1 or not gauche.isupper() or gauche == "E":
            raise ValueError("ligne " + str(numero) + " : partie gauche invalide")

        if droite == "":
            raise ValueError("ligne " + str(numero) + " : partie droite manquante")

        if droite == "E":
            droite = ""  # E désigne le mot vide

        # Chaque lettre doit être valide (E n'est pas une lettre utilisable ici)
        for c in droite:
            if not c.isalpha() or c == "E":
                raise ValueError("ligne " + str(numero) + " : caractère invalide " + c)

        regles.add((gauche, droite))

    return regles, "S"


def analyser_mots(lignes):
    # Renvoie la liste des mots. Le mot E devient "".
    mots = []
    for ligne in lignes:
        texte = ligne.replace(" ", "").replace("\t", "").replace("\n", "")
        if texte == "":
            continue  # ligne vide : on l'ignore
        if texte == "E":
            texte = ""
        mots.append(texte)
    return mots


def lire_grammaire(chemin):
    f = open(chemin, encoding="utf-8")
    lignes = f.readlines()
    f.close()
    return analyser_grammaire(lignes)


def lire_mots(chemin):
    f = open(chemin, encoding="utf-8")
    lignes = f.readlines()
    f.close()
    return analyser_mots(lignes)