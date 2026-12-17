#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IMAGE -> G-CODE POUR FRAISEUSE CNC VEVOR 3018
Transforme une image en dessin pointille (un point par descente du stylo).

Installation :
    py -m pip install pillow numpy

Lancement :
    py image_vers_gcode_12mm.py

Repere utilise :
    X0 Y0 = centre de la feuille
    Z0    = stylo en contact avec la feuille
    Z positif = stylo leve

IMPORTANT :
- Le dessin est ajuste dans un carre de 12 x 12 mm en conservant ses proportions.
- Le programme genere des points, pas des lignes continues.
- Verifier le zero machine, les courses et les hauteurs avant tout usinage.
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageTk

# ------------------------- PARAMETRES DU DESSIN -------------------------

ZONE_MM = 12.0            # largeur/hauteur maximale du dessin
PAS_MM = 0.35             # distance entre les positions possibles des points
SEUIL_NOIR = 170          # pixel plus sombre que cette valeur = point (0 a 255)
Z_CONTACT = 0.0           # stylo sur la feuille
Z_LEVE = 2.0              # stylo leve
VITESSE_Z = 200           # avance verticale en mm/min
PAUSE_SECONDES = 0.08     # petite pause stylo pose (0 pour desactiver)
MARGE_APERCU = 24
TAILLE_APERCU = 560


def ouvrir_et_preparer_image(chemin):
    """Ouvre l'image, corrige son orientation et la convertit en niveaux de gris."""
    image = Image.open(chemin)
    image = ImageOps.exif_transpose(image)

    # Les images transparentes sont placees sur un fond blanc.
    if image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info):
        image = image.convert("RGBA")
        fond = Image.new("RGBA", image.size, "white")
        image = Image.alpha_composite(fond, image).convert("RGB")

    return image.convert("L")


def generer_points(image_gris):
    """
    Echantillonne l'image sur une grille reguliere.
    Chaque pixel sombre rencontre devient un point de dessin.
    Les coordonnees sont centrees autour de X0 Y0.
    """
    largeur_px, hauteur_px = image_gris.size

    # L'image tient dans un carre de 12 mm sans etre deformee.
    mm_par_pixel = ZONE_MM / max(largeur_px, hauteur_px)
    largeur_mm = largeur_px * mm_par_pixel
    hauteur_mm = hauteur_px * mm_par_pixel

    tableau = np.asarray(image_gris, dtype=np.uint8)
    points = []

    # Grille de positions au centre de chaque cellule de pas PAS_MM.
    nx = max(1, int(np.ceil(largeur_mm / PAS_MM)))
    ny = max(1, int(np.ceil(hauteur_mm / PAS_MM)))

    for j in range(ny):
        y_mm = -hauteur_mm / 2 + (j + 0.5) * hauteur_mm / ny
        y_px = int(round((j + 0.5) * hauteur_px / ny - 0.5))
        y_px = min(max(y_px, 0), hauteur_px - 1)

        # Parcours en serpentin pour limiter les grands deplacements a vide.
        indices_x = range(nx) if j % 2 == 0 else range(nx - 1, -1, -1)

        for i in indices_x:
            x_mm = -largeur_mm / 2 + (i + 0.5) * largeur_mm / nx
            x_px = int(round((i + 0.5) * largeur_px / nx - 0.5))
            x_px = min(max(x_px, 0), largeur_px - 1)

            if tableau[y_px, x_px] < SEUIL_NOIR:
                points.append((x_mm, y_mm))

    return points, largeur_mm, hauteur_mm


def creer_apercu(points, largeur_mm, hauteur_mm, chemin_sortie=None):
    """Cree une image PNG avec les points et le cadre de 12 x 12 mm."""
    cote = TAILLE_APERCU
    marge = MARGE_APERCU
    img = Image.new("RGB", (cote, cote), "white")
    draw = ImageDraw.Draw(img)

    echelle = (cote - 2 * marge) / ZONE_MM
    centre = cote / 2

    # Cadre exterieur de la zone de travail 12 x 12 mm.
    demi = ZONE_MM * echelle / 2
    draw.rectangle(
        (centre - demi, centre - demi, centre + demi, centre + demi),
        outline=(180, 180, 180), width=2
    )

    # Axes passant par l'origine.
    draw.line((centre - demi, centre, centre + demi, centre), fill=(225, 225, 225), width=1)
    draw.line((centre, centre - demi, centre, centre + demi), fill=(225, 225, 225), width=1)

    rayon = max(1, int(echelle * PAS_MM * 0.16))
    for x, y in points:
        px = centre + x * echelle
        py = centre - y * echelle
        draw.ellipse((px - rayon, py - rayon, px + rayon, py + rayon), fill="black")

    if chemin_sortie:
        img.save(chemin_sortie)

    return img


def creer_gcode(points, chemin):
    """Ecrit un G-code GRBL : stylo leve pendant les trajets, pose a chaque point."""
    lignes = [
        "( Dessin pointille genere depuis une image )",
        "( Zone maximale : 12 x 12 mm )",
        "( Origine X0 Y0 : centre de la feuille )",
        "( Z0 : stylo en contact avec la feuille )",
        "( Z2 : stylo leve )",
        "G21             (Unites en millimetres)",
        "G90             (Coordonnees absolues)",
        "G17             (Plan XY)",
        "G94             (Avance en mm/min)",
        f"G0 Z{Z_LEVE:.2f}  (Lever le stylo)",
    ]

    for numero, (x, y) in enumerate(points, start=1):
        lignes.append(f"( Point {numero} )")
        lignes.append(f"G0 X{x:.3f} Y{y:.3f}  (Aller au point)")
        lignes.append(f"G1 Z{Z_CONTACT:.2f} F{VITESSE_Z}  (Poser le stylo)")
        if PAUSE_SECONDES > 0:
            lignes.append(f"G4 P{PAUSE_SECONDES:.2f}  (Pause)")
        lignes.append(f"G0 Z{Z_LEVE:.2f}  (Lever le stylo)")

    lignes.extend([
        f"G0 Z{Z_LEVE + 1:.2f}  (Hauteur de securite)",
        "G0 X0 Y0       (Retour au centre, stylo leve)",
        "M5",
        "M30            (Fin du programme)",
    ])

    Path(chemin).write_text("\n".join(lignes) + "\n", encoding="utf-8")


class Application:
    def __init__(self, root):
        self.root = root
        self.root.title("Convertisseur image vers G-code - CNC 12 x 12 mm")
        self.root.geometry("850x760")
        self.root.minsize(700, 650)

        self.chemin_image = None
        self.points = []
        self.largeur_mm = 0
        self.hauteur_mm = 0
        self.apercu_tk = None

        titre = tk.Label(
            root, text="Convertisseur image vers G-code",
            font=("Arial", 19, "bold")
        )
        titre.pack(pady=(15, 5))

        infos = tk.Label(
            root,
            text="Zone 12 x 12 mm | Origine au centre | Z0 = stylo sur la feuille",
            font=("Arial", 10)
        )
        infos.pack(pady=(0, 12))

        barre = tk.Frame(root)
        barre.pack(pady=5)

        tk.Button(
            barre, text="1. Choisir une image", command=self.choisir_image,
            font=("Arial", 11), padx=12, pady=7
        ).pack(side=tk.LEFT, padx=6)

        tk.Button(
            barre, text="2. Generer l'apercu", command=self.generer_apercu,
            font=("Arial", 11), padx=12, pady=7
        ).pack(side=tk.LEFT, padx=6)

        tk.Button(
            barre, text="3. Telecharger le G-code", command=self.telecharger_gcode,
            font=("Arial", 11), padx=12, pady=7
        ).pack(side=tk.LEFT, padx=6)

        self.nom_image = tk.Label(root, text="Aucune image selectionnee", fg="#555")
        self.nom_image.pack(pady=5)

        self.zone_apercu = tk.Label(
            root, text="L'aperçu du dessin apparaitra ici.",
            width=70, height=28, relief=tk.GROOVE, bg="white"
        )
        self.zone_apercu.pack(padx=15, pady=12, expand=True)

        self.infos_resultat = tk.Label(
            root, text="Choisis une image pour commencer.",
            font=("Arial", 10), justify=tk.LEFT
        )
        self.infos_resultat.pack(pady=8)

        avertissement = (
            "Avant l'envoi a la CNC : regler X0/Y0 au centre de la feuille et Z0 "
            "au contact du stylo. Faire un essai a vide et verifier les limites."
        )
        tk.Label(
            root, text=avertissement, fg="#9b3b20",
            wraplength=780, justify=tk.CENTER
        ).pack(padx=15, pady=(0, 14))

    def choisir_image(self):
        chemin = filedialog.askopenfilename(
            title="Choisir une image",
            filetypes=[
                ("Images", "*.png *.jpg *.jpeg *.bmp *.webp"),
                ("Tous les fichiers", "*.*")
            ]
        )
        if chemin:
            self.chemin_image = chemin
            self.nom_image.config(text=f"Image : {Path(chemin).name}")
            self.points = []
            self.zone_apercu.config(image="", text="Clique sur « Generer l'apercu ».")
            self.infos_resultat.config(text="Image chargee. Genere maintenant l'apercu.")

    def generer_apercu(self):
        if not self.chemin_image:
            messagebox.showwarning("Image manquante", "Choisis d'abord une image.")
            return

        try:
            image = ouvrir_et_preparer_image(self.chemin_image)
            self.points, self.largeur_mm, self.hauteur_mm = generer_points(image)

            if not self.points:
                messagebox.showwarning(
                    "Aucun point",
                    "Aucun point n'a ete trouve. Essaie une image plus sombre ou augmente SEUIL_NOIR dans le script."
                )
                return

            apercu = creer_apercu(self.points, self.largeur_mm, self.hauteur_mm)
            apercu.thumbnail((TAILLE_APERCU, TAILLE_APERCU))
            self.apercu_tk = ImageTk.PhotoImage(apercu)
            self.zone_apercu.config(image=self.apercu_tk, text="")
            self.infos_resultat.config(
                text=(
                    f"{len(self.points)} points | Dessin : "
                    f"{self.largeur_mm:.2f} x {self.hauteur_mm:.2f} mm | "
                    f"Pas de grille : {PAS_MM} mm"
                )
            )
        except Exception as erreur:
            messagebox.showerror("Erreur", f"Impossible de traiter l'image :\n{erreur}")

    def telecharger_gcode(self):
        if not self.points:
            messagebox.showwarning("Aucun dessin", "Genere d'abord l'apercu.")
            return

        nom = Path(self.chemin_image).stem + "_12x12.gcode"
        chemin = filedialog.asksaveasfilename(
            title="Enregistrer le G-code",
            defaultextension=".gcode",
            initialfile=nom,
            filetypes=[("Fichier G-code", "*.gcode"), ("Tous les fichiers", "*.*")]
        )
        if not chemin:
            return

        try:
            creer_gcode(self.points, chemin)
            chemin_png = str(Path(chemin).with_suffix("")) + "_apercu.png"
            creer_apercu(
                self.points, self.largeur_mm, self.hauteur_mm, chemin_png
            )
            messagebox.showinfo(
                "Fichiers generes",
                f"G-code enregistre :\n{chemin}\n\nApercu PNG enregistre :\n{chemin_png}"
            )
        except Exception as erreur:
            messagebox.showerror("Erreur", f"Impossible d'enregistrer le G-code :\n{erreur}")


def main():
    root = tk.Tk()
    Application(root)
    root.mainloop()


if __name__ == "__main__":
    main()
