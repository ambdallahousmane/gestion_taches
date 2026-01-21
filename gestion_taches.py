taches = []

def ajouter_tache(tache):
    taches.append(tache)

def supprimer_tache(tache):
    if tache in taches:
        taches.remove(tache)
