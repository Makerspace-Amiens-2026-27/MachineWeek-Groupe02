---
layout: default
title: Jour 2
parent: Journal de bord
has_children: true
---





**Séance :** planifiée · **Durée :** 5h

## Fait

Mis en service de la machine 

Fabrication du porte-feutre

Ecrire son premeier G-code

Poser le zéro de la pièce et tracer au feutre 

Dessin 
Préparation du G-code avec Kiri:moto

Fraisage de la pièce en mousse 

 
## 11. Tests de déplacement des axes

Nous avons réalisé plusieurs tests pour vérifier le fonctionnement des axes X, Y et Z à l'aide de commandes G-code.

<video controls width="600">
  <source src="../../assets/images/machine.mp4" type="video/mp4">
  Votre navigateur ne supporte pas la lecture vidéo.
</video>

### 11.1. Test de déplacement de l'axe X

Commande envoyée :

```gcode
G91 G0 X100
```

Cette commande demande un déplacement relatif de 100 mm sur l'axe X.


![Déplacement en X](../../assets\images\deplacementx.png) 
### 11.2. Test de déplacement de l'axe Y

Commande envoyée :

```gcode
G91 G0 Y100
```

Résultat observé :

| Axe | Position affichée |
|---|---:|
| X | 00 |
| Y | 100 |
| Z | 00 |

L'axe Y a effectué un déplacement de 100 mm.


### 11.3. Test de déplacement de l'axe Z

Commande envoyée :

```gcode
G91 G0 Z100
```
A ce niveau nous avons eu un problèmes de limitations de distance.


---

## 12. Analyse d'un programme G-code

Le G-code est un langage de programmation utilisé pour donner des instructions à une machine CNC. Chaque ligne correspond à une action ou à un déplacement.

### 12.1. Programme étudié

Voici le programme initial analysé :

```gcode
G21 G90
G92 X0 Y0 Z0
G0 Z5
G0 X10 Y10
M3 S1000
G1 Z-1 F200
G1 X50 Y10 F600
G1 X50 Y50
G1 X10 Y50
G1 X10 Y10
G0 Z5
M5
G0 X0 Y0
M30
```

### 12.2. Explication des instructions

| Ligne | Code G | Explication |
|---|---|---|
| 1 | G21 G90 | Utilise les millimètres et les coordonnées absolues. |
| 2 | G92 X0 Y0 Z0 | Définit la position actuelle comme origine. |
| 3 | G0 Z5 | Remonte rapidement l'outil à 5 mm. |
| 4 | G0 X10 Y10 | Déplace rapidement l'outil au point X10 Y10. |
| 5 | M3 S1000 | Démarre la broche dans le sens horaire avec une consigne de vitesse de 1000. |
| 6 | G1 Z-1 F200 | Descend l'outil de 1 mm à une vitesse de 200 mm/min. |
| 7 | G1 X50 Y10 F600 | Déplace l'outil vers X50 Y10 à 600 mm/min. |
| 8 | G1 X50 Y50 | Déplace l'outil vers X50 Y50. |
| 9 | G1 X10 Y50 | Déplace l'outil vers X10 Y50. |
| 10 | G1 X10 Y10 | Ramène l'outil au point X10 Y10. |
| 11 | G0 Z5 | Remonte rapidement l'outil à 5 mm. |
| 12 | M5 | Arrête la rotation de la broche. |
| 13 | G0 X0 Y0 | Ramène l'outil à l'origine X0 Y0. |
| 14 | M30 | Termine le programme. |

### 12.3. Les trois parties principales d'un programme

#### 1. L'en-tête

Cette partie prépare la machine avant le travail. Elle définit les unités, l'origine et la position de départ de l'outil. La broche ne tourne pas encore.

- `G21` : travaille en millimètres.
- `G90` : utilise les coordonnées absolues.
- `G92 X0 Y0 Z0` : place l'origine là où se trouve l'outil.
- `G0 Z5` : remonte rapidement l'outil à 5 mm.
- `G0 X10 Y10` : déplace l'outil vers le premier point.
- `M3 S1000` : démarre la broche dans le sens horaire.

#### 2. La partie travail

C'est la partie où la machine réalise les déplacements nécessaires à l'usinage. La broche est activée et l'outil suit les coordonnées programmées.

- `G1 Z-1 F200` : descend l'outil de 1 mm dans la matière.
- `G1 X50 Y10 F600` : déplace l'outil vers la droite.
- `G1 X50 Y50` : déplace l'outil vers l'arrière.
- `G1 X10 Y50` : déplace l'outil vers la gauche.
- `G1 X10 Y10` : revient au point de départ.

#### 3. La fin du programme

Cette partie permet de retirer l'outil de la matière, d'arrêter la broche et de ramener la machine à une position de sécurité.

- `G0 Z5` : remonte l'outil.
- `M5` : arrête la broche.
- `G0 X0 Y0` : ramène l'outil à l'origine.
- `M30` : termine le programme.

---

##  Adaptation du programme pour un feutre

L'objectif est d'adapter le programme initial afin de remplacer la fraise par un feutre. La machine ne réalisera donc plus un usinage, mais un tracé sur une surface.

###  Modifications apportées

Les principales modifications sont les suivantes :

- Suppression de la commande `G92` dans cette version du programme.
- Suppression de la commande `M3` car le feutre ne nécessite pas de rotation.
- Suppression de la commande `M5`.
- Réduction de la hauteur de sécurité à 2 mm.
- Modification de la profondeur de contact à -0,5 mm.
- Conservation des déplacements X et Y pour dessiner un carré.

###  Programme adapté

```gcode
G21 G90
G0 Z2
G0 X10 Y10
G1 Z-0.5 F200
G1 X50 Y10 F600
G1 X50 Y50
G1 X10 Y50
G1 X10 Y10
G0 Z2
G0 X0 Y0
M30
```

###  Explication du tracé

#### En-tête

- `G21` : travaille en millimètres.
- `G90` : utilise les coordonnées absolues.
- `G0 Z2` : place le feutre à 2 mm au-dessus de la surface.
- `G0 X10 Y10` : positionne le feutre au premier point du tracé.

#### Partie travail

- `G1 Z-0.5 F200` : descend le feutre jusqu'à la position de contact avec la surface.
- `G1 X50 Y10 F600` : trace le premier côté du carré vers la droite.
- `G1 X50 Y50` : trace le deuxième côté.
- `G1 X10 Y50` : trace le troisième côté vers la gauche.
- `G1 X10 Y10` : termine le carré en revenant au point de départ.

#### Fin du programme

- `G0 Z2` : relève le feutre.
- `G0 X0 Y0` : ramène l'outil à l'origine.
- `M30` : termine le programme.

###  Fichier du programme : Carre-feutre.nc

Le programme final peut être enregistré dans un fichier nommé `Carre-feutre.nc`.

```gcode
G21 G90
G0 Z2
G0 X10 Y10
G1 Z-0.5 F200
G1 X50 Y10 F600
G1 X50 Y50
G1 X10 Y50
G1 X10 Y10
G0 Z2
G0 X0 Y0
M30
```

###  Résultat

Le programme permet de tracer un carré de 40 mm de côté à l'aide du feutre.

Les quatre sommets du carré sont :

| Point | Coordonnées |
|---|---|
| A | (10 ; 10) |
| B | (50 ; 10) |
| C | (50 ; 50) |
| D | (10 ; 50) |

La machine suit successivement ces quatre points avant de relever le feutre et de revenir à son origine.

![feutres](../../assets/images/feutres.jpeg) 
<video controls width="600">
  <source src="../../assets/images/carré.mp4" type="video/mp4">
  Votre navigateur ne supporte pas la lecture vidéo.
</video>
![initiale](../../assets/images/initiale.jpeg)

## Reste a faire 
Nous n'avons pas réussir à prendre en main le logiciel Kiri:moto 



##  Conclusion

Cette étude nous a permis de découvrir le fonctionnement d'une fraiseuse CNC 3 axes, d'identifier ses principaux composants mécaniques et électroniques et de comprendre le rôle des paramètres du firmware GRBL.

Nous avons également appris à utiliser les commandes G-code pour contrôler les déplacements de la machine. Enfin, nous avons adapté un programme initialement destiné au fraisage afin de réaliser un tracé au feutre sous la forme d'un carré.

Cette manipulation nous a permis de mieux comprendre le fonctionnement d'une machine à commande numérique et les possibilités offertes par la programmation G-code.
