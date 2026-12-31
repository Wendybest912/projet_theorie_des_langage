# main.py
# Programme principal : lit la grammaire, la transforme, construit l'automate
# et teste les mots.
# Utilisation : python3 src/main.py grammaire.txt mots.txt
import sys
from grammaire import EchecTransformation, formater_regle
from lecture import lire_grammaire, lire_mots
from nettoyage import enlever_inutiles, decouper
from epsilon import supprimer_epsilon
from sup_regles import supprimer_unitaires
from analyse import est_lineaire_droite, est_lineaire_gauche, verifier_forme, est_recursif_droite
from gauche import gauche_vers_droite
from composantes import coller_morceaux
from automate import grammaire_in_automate
from reconnaissance import accepte


def afficher(titre, g):
    regles, axiome = g
    print("--- " + titre)
    if len(regles) == 0:
        print("   (aucune règle)")
    for regle in sorted(regles, key=lambda r: (r[0] != axiome, r)):
        print("   " + formater_regle(regle))
    print()


def afficher_automate(afn):
    print("--- Automate")
    print("   état initial :", afn["initial"])
    print("   états finaux :", sorted(afn["finaux"]))
    for (etat, lettre), cibles in sorted(afn["transitions"].items()):
        print("   " + etat + " --" + lettre + "--> " + ", ".join(sorted(cibles)))
    print()


def transformer(g):

    # 1. on enlève ce qui ne sert à rien
    g = enlever_inutiles(g)
    afficher("Après nettoyage", g)

    # 2. on supprime les règles X -> E
    g = supprimer_epsilon(g)
    afficher("Après suppression des epsilon-règles", g)

    # 3. on supprime les règles X -> Y (après l'étape 2, car elle peut en créer)
    g = supprimer_unitaires(g)
    afficher("Après suppression des règles unité", g)

    # 4. on nettoie de nouveau : les étapes 2 et 3 laissent des symboles inutiles
    g = enlever_inutiles(g)
    afficher("Après nettoyage", g)

    # 5. droite (rien à faire), gauche (on convertit), sinon collage (composantes.py)
    #    (échec si un non-terminal revient ailleurs qu'en fin de règle)
    if est_lineaire_droite(g[0]):
        print("La grammaire est linéaire à droite.\n")
    elif est_lineaire_gauche(g[0]):
        print("La grammaire est linéaire à gauche : on la convertit.\n")
        g = gauche_vers_droite(g)
        afficher("Après conversion gauche vers droite", g)
        g = supprimer_unitaires(g)     # la conversion peut créer des règles unité
        g = enlever_inutiles(g)        # et des symboles inutiles
        afficher("Après nettoyage", g)
    else:
        print("Ni linéaire à droite ni à gauche : on colle les morceaux bout à bout.\n")
        g = coller_morceaux(g)
        afficher("Après collage", g)
        g = supprimer_unitaires(g)
        g = enlever_inutiles(g)
        afficher("Après nettoyage", g)

    # 6. si une règle n'est toujours pas de la forme w ou wY, on s'arrête ici
    verifier_forme(g[0])

    # 7. on coupe les règles à plusieurs lettres : X -> abY devient X -> aA, A -> bY
    g = decouper(g)
    afficher("Après découpage (grammaire récursive droite)", g)

    # 8. contrôle final : si ça échoue, c'est un bug dans notre code
    if not est_recursif_droite(g[0]):
        raise EchecTransformation("Erreur interne : la forme finale est incorrecte")
    return g


def main():
    if len(sys.argv) != 3:
        print("usage : python3 src/main.py grammaire.txt mots.txt")
        sys.exit(1)


    try:
        g = lire_grammaire(sys.argv[1])
        mots = lire_mots(sys.argv[2])
    except (ValueError, OSError) as erreur:
        print("Problème de lecture :", erreur)
        sys.exit(1)

    afficher("Grammaire lue", g)


    try:
        g = transformer(g)
    except EchecTransformation as erreur:
        print("ECHEC : la grammaire n'a pas pu être rendue récursive droite.")
        print(erreur)
        print("Cet échec ne prouve pas que le langage n'est pas régulier.")
        sys.exit(1)

    if len(g[0]) == 0:
        print("Le langage de la grammaire est vide : aucun mot ne sera accepté.\n")


    afn = grammaire_in_automate(g)
    afficher_automate(afn)

    print("--- Reconnaissance des mots")
    for mot in mots:
        affichage = mot
        if mot == "":
            affichage = "E"
        if accepte(afn, mot):
            print("   " + affichage + " : accepté")
        else:
            print("   " + affichage + " : refusé")


if __name__ == "__main__":
    main()