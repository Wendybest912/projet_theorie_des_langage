# interface.py
# Interface graphique (Tkinter). Elle n'ajoute aucun algorithme : elle appelle
# les mêmes fonctions que main.py.
# Utilisation : python3 src/interface.py
#emojis copier à partir du site https://emojipedia.org/

import contextlib
import glob
import io
import os
import tkinter as tk
from tkinter import ttk, filedialog

from grammaire import EchecTransformation
from lecture import analyser_grammaire, analyser_mots
from main import afficher, afficher_automate, transformer
from automate import grammaire_in_automate
from reconnaissance import accepte

EXEMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tests")

FOND = "#1e1e2e"
CARTE = "#2a2a3c"
TEXTE = "#e4e4ef"
ACCENT = "#8b7cf6"
VERT = "#5fd68a"
ROUGE = "#ff6b7a"


def zone_texte(parent, hauteur=8, largeur=30):
    return tk.Text(parent, height=hauteur, width=largeur, bg=CARTE, fg=TEXTE,
                   insertbackground=TEXTE, relief="flat", padx=10, pady=8,
                   font=("Courier", 12), undo=True)


class Interface:
    def __init__(self, fenetre):
        fenetre.title("Grammaires et automates")
        fenetre.geometry("960x620")
        fenetre.minsize(720, 480)
        fenetre.configure(bg=FOND)

        style = ttk.Style(fenetre)
        style.theme_use("clam")
        style.configure(".", background=FOND, foreground=TEXTE, borderwidth=0,
                        bordercolor=CARTE, lightcolor=CARTE, darkcolor=CARTE,
                        troughcolor=FOND)
        style.configure("TScrollbar", background=CARTE, arrowcolor=TEXTE)
        style.configure("Titre.TLabel", font=("Helvetica", 18, "bold"))
        style.configure("TButton", background=CARTE, padding=(12, 6))
        style.map("TButton", background=[("active", "#3a3a52")])
        style.configure("Lancer.TButton", background=ACCENT, foreground="white",
                        font=("Helvetica", 12, "bold"), padding=8)
        style.map("Lancer.TButton", background=[("active", "#7465e0")])
        style.configure("TNotebook.Tab", background=CARTE, padding=(16, 6))
        style.map("TNotebook.Tab", background=[("selected", ACCENT)])
        style.configure("TCombobox", fieldbackground=CARTE, background=CARTE,
                        arrowcolor=TEXTE)
        style.map("TCombobox", fieldbackground=[("readonly", CARTE)],
                  foreground=[("readonly", TEXTE)])

        ttk.Label(fenetre, text="Grammaire  →  Automate", style="Titre.TLabel").pack(
            anchor="w", padx=16, pady=(14, 8))

        corps = ttk.Frame(fenetre)
        corps.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        # Colonne de gauche : les entrées
        gauche = ttk.Frame(corps)
        gauche.pack(side="left", fill="y", padx=(0, 14))

        ttk.Label(gauche, text="Exemple").pack(anchor="w")
        # les numéros : g1.txt -> "1" (ses mots sont dans m1.txt)
        noms = sorted((os.path.basename(f)[1:-4] for f in glob.glob(os.path.join(EXEMPLES, "g*.txt"))),
                      key=lambda n: (len(n), n))
        self.choix = ttk.Combobox(gauche, values=noms, state="readonly")
        self.choix.pack(fill="x", pady=(2, 10))
        self.choix.bind("<<ComboboxSelected>>", self.charger_exemple)

        self.grammaire = self.entree(gauche, "Grammaire")
        self.mots = self.entree(gauche, "Mots (un par ligne)")
        ttk.Button(gauche, text="▶  Lancer", style="Lancer.TButton",
                   command=self.lancer).pack(fill="x")

        # Colonne de droite : les résultats
        self.onglets = ttk.Notebook(corps)
        self.onglets.pack(side="left", fill="both", expand=True)
        self.resultats = self.onglet("Mots reconnus")
        self.etapes = self.onglet("Transformations")
        self.automate = self.onglet("Automate")
        self.resultats.tag_configure("ok", foreground=VERT)
        self.resultats.tag_configure("non", foreground=ROUGE)

        if noms:
            self.choix.current(0)
            self.charger_exemple()

    def entree(self, parent, titre):
        ligne = ttk.Frame(parent)
        ligne.pack(fill="x")
        ttk.Label(ligne, text=titre).pack(side="left")
        zone = zone_texte(parent)
        ttk.Button(ligne, text="Ouvrir…", command=lambda: self.ouvrir(zone)).pack(side="right")
        zone.pack(fill="both", expand=True, pady=(4, 10))
        return zone

    def onglet(self, titre):
        cadre = ttk.Frame(self.onglets)
        zone = zone_texte(cadre)
        barre = ttk.Scrollbar(cadre, command=zone.yview)
        zone.configure(yscrollcommand=barre.set, state="disabled")
        barre.pack(side="right", fill="y")
        zone.pack(side="left", fill="both", expand=True)
        self.onglets.add(cadre, text=titre)
        return zone

    def remplir(self, zone, chemin):
        try:
            with open(chemin, encoding="utf-8-sig") as f:
                contenu = f.read()
        except (OSError, ValueError) as erreur:
            self.ecrire(self.resultats, "Problème de lecture : " + str(erreur), "non")
            return
        zone.delete("1.0", "end")
        zone.insert("1.0", contenu)

    def ouvrir(self, zone):
        chemin = filedialog.askopenfilename()
        if chemin:
            self.remplir(zone, chemin)
            self.effacer()

    def charger_exemple(self, evenement=None):
        numero = self.choix.get()
        self.remplir(self.grammaire, os.path.join(EXEMPLES, "g" + numero + ".txt"))
        self.remplir(self.mots, os.path.join(EXEMPLES, "m" + numero + ".txt"))
        self.effacer()

    def effacer(self):
        for zone in (self.resultats, self.etapes, self.automate):
            zone.configure(state="normal")
            zone.delete("1.0", "end")
            zone.configure(state="disabled")

    def ecrire(self, zone, texte, couleur=None):
        zone.configure(state="normal")
        zone.insert("end", texte + "\n", couleur or ())
        zone.configure(state="disabled")

    def lancer(self):
        self.effacer()
        self.onglets.select(0)
        journal = io.StringIO()  # récupère ce que main.py affiche
        try:
            g = analyser_grammaire(self.grammaire.get("1.0", "end").splitlines())
            mots = analyser_mots(self.mots.get("1.0", "end").splitlines())
            with contextlib.redirect_stdout(journal):
                afficher("Grammaire lue", g)
                g = transformer(g)
        except ValueError as erreur:
            self.ecrire(self.resultats, "Problème de lecture : " + str(erreur), "non")
            return
        except EchecTransformation as erreur:
            self.ecrire(self.etapes, journal.getvalue())
            self.ecrire(self.resultats, "ÉCHEC : la grammaire n'a pas pu être rendue "
                        "récursive droite.\n\n" + str(erreur) + "\n\nCet échec ne prouve "
                        "pas que le langage n'est pas régulier.", "non")
            return

        self.ecrire(self.etapes, journal.getvalue())
        afn = grammaire_in_automate(g)
        dessin = io.StringIO()
        with contextlib.redirect_stdout(dessin):
            afficher_automate(afn)
        self.ecrire(self.automate, dessin.getvalue())

        if len(g[0]) == 0:
            self.ecrire(self.resultats, "Le langage de la grammaire est vide.\n")
        for mot in mots:
            ok = accepte(afn, mot)
            self.ecrire(self.resultats,
                        ("✔  " if ok else "✘  ") + (mot or "E") + (" : accepté" if ok else " : refusé"),
                        "ok" if ok else "non")


if __name__ == "__main__":
    fenetre = tk.Tk()
    Interface(fenetre)
    fenetre.mainloop()