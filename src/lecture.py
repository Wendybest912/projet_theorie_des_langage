import string

MAJUSCULES = string.ascii_uppercase.replace("E", "")  # E désigne le mot vide
#on fait import string car on veut vérifier que les caractères sont des lettres, et pas des chiffres ou des symboles. On ne veut pas non plus de E, qui désigne le mot vide.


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
            continue  # ligne vide

        if texte.count("->") != 1:
            raise ValueError("ligne " + str(numero) + " : il faut exactement une flèche '->'")

        gauche, droite = texte.split("->")

        # La partie gauche doit être une seule majuscule (et pas E)
        if len(gauche) != 1 or gauche not in MAJUSCULES: 
            raise ValueError("ligne " + str(numero) + " : partie gauche invalide")

        if droite == "":
            raise ValueError("ligne " + str(numero) + " : partie droite manquante")

        if droite == "E":
            droite = ""  # E désigne le mot vide

        # Vérification lettre partie droite
        for c in droite:
            if c not in MAJUSCULES and c not in string.ascii_lowercase: #c'est a dire que c'est ni une majuscule ni une minuscule
                raise ValueError("ligne " + str(numero) + " : caractère invalide " + c)

        regles.add((gauche, droite)) # ajoute la règle à l'ensemble des règles

    return regles, "S"


def analyser_mots(lignes):
    # Renvoie la liste des mots.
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
    f = open(chemin, encoding="utf-8-sig") # utf-8-sig ignore le BOM, caractère invisible de Windows : sans ça "S -> a" serait lu "\ufeffS -> a" 
    lignes = f.readlines()
    f.close()
    return analyser_grammaire(lignes)


def lire_mots(chemin):
    f = open(chemin, encoding="utf-8-sig")
    lignes = f.readlines()
    f.close()
    return analyser_mots(lignes)