"Reconnaissance d'un mot par un AFN. "

def accepte(afn, mot):
    courants = {afn["initial"]}
    for lettre in mot:
        suivants = set()
        for q in courants:
            if (q, lettre) in afn["transitions"]:
                for r in afn["transitions"][(q, lettre)]:
                    suivants.add(r)
        if len(suivants) == 0:
            return False
        courants = suivants
    for q in courants:
        if q in afn["finaux"]:
            return True
    return False