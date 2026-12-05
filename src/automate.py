from grammaire import est_terminal

FIN = "#"

def add_transitions(transitions, qn, t, qn1):
    if (qn, t) not in transitions:
        transitions[(qn, t)] = set()
    transitions[(qn, t)].add(qn1)


def grammaire_in_automate(grammaire):
    regles, axiome = grammaire

    etats = {axiome, FIN }
    alphabet = set()
    finaux = {FIN}
    transitions = {}
    n = 0

    for alpha, beta  in regles:
        etats.add(alpha)

        if beta == "" :
            finaux.add(alpha)
            continue

        if est_terminal(beta[-1]):
            lettres = beta
            etat_suivant = FIN
        else:
            lettres = beta[:-1]
            etat_suivant = beta[-1]
            etats.add(etat_suivant)

        if lettres == "":
            raise ValueError("appeler simplifier d'abord")

        alpha_copie = alpha

        for i in range(len(lettres)):
            alphabet.add(lettres[i])

            if i == len(lettres) - 1:
                arrive = etat_suivant
            else:
                n += 1
                arrive = "qi_" + str(n)
                etats.add(arrive)
            add_transitions(transitions, alpha_copie, lettres[i], arrive )
            alpha_copie = arrive
    return {"etats" : etats, "alphabet" : alphabet, "initial" : axiome, "finaux" : finaux, "transitions" : transitions} 


def inverser_afn(afn):
    if len(afn["finaux"]) != 1:
            raise ValueError("inverser_afn : il faut exactement un état final")
    
    ancien_final = list(afn["finaux"])[0]

    inverse = {}
    for (q, a), cibles in afn["transitions"].items():
        for r in cibles:
            add_transitions(inverse, r, a, q)

    return {
        "etats": afn["etats"], "alphabet": afn["alphabet"], "transitions": inverse, "initial": ancien_final, "finaux": {afn["initial"]},
    }


        
                