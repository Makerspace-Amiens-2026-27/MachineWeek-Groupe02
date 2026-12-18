---
layout: default
title: "2026-12-14 : découpe laser du boîtier"
parent: Étudiant 1
grand_parent: Journal de bord
---



**Séance :** planifiée · **Durée :** 7h

## Fait

Positionnement: CAO et impression 3D 

Une équerre à nervure, du modèle 3D 

Découpe du boîtier en contreplaqué 3 mm. Premier assemblage à blanc.

Positionnement et découpe laser 

Formation de l'équipe et répartition des rôles

Création du repo 

Audit de lla machine 

## Positionnement: CAO et impression 3D

![Piece 3D](docs\assets\images\piece3d1.jpeg)
![Piece 3D](assets\images\piece3d2.jpeg)

##  Découpe laser 
![Découpe Laser ](assets\images\découpe1.jpeg)
![Découpe Laser ](assets\images\découpe2.jpeg)

## Formation des groupes 

| Rôle | Responsable | Backup | Ce qu'il couvre |
|---|---|---|---|
| Mécanique / CAO | Lhynne | Pauline| Conception, impression, assemblage |
| Électronique | Jean-Baptiste | Blaise| Schéma, câblage, PCB |
| Logiciel / firmware | Irfane | Blaise | Code embarqué, tests logiciels |
| Coordination documentation | Irfane | Blaise | Cohérence du site, structure, relecture finale |
| Coordination / planning | Lhynne | Irfane | Suivi des délais, animation des réunions |

## Audit de la machine

# Documentation technique – Fraiseuse CNC 3 axes

## 1. Présentation de la partie mécanique

### 1.1. Commandes de déplacement

La fraiseuse CNC est contrôlée à l'aide d'une manette connectée à la carte de contrôle située à l'arrière de la machine.

| Commande | Fonction |
|---|---|
| X+ | Déplace la fraise vers la gauche |
| X- | Déplace la fraise vers la droite |
| Y+ | Fait avancer le plateau |
| Y- | Fait reculer le plateau |
| Z+ | Fait monter la fraise |
| Z- | Fait descendre la fraise |
| OK / SPINDLE | Active la rotation de la broche |
| EXIT STEP | Sélectionne le déplacement : 0.1 – 1 – 5 – 10 |

![Manette CNC](assets\images\mannettes.png) 

### 1.2. Identification des composants mécaniques

Nous nous sommes servis de l'intelligence artificielle pour nous aider à identifier les noms exacts de certains composants.

| Composant | Fonction |
|---|---|
| Bloc d'alimentation | Fournit le courant électrique à la machine. |
| Chaîne porte-câbles | Guide et protège les fils électriques pendant les déplacements des axes. |
| Moteur de l'axe Y | Permet de déplacer le plateau d'avant en arrière. |
| Moteur de l'axe X | Permet de déplacer la fraise de droite à gauche. |
| Moteur de broche | Permet la rotation de la fraise. |
| Vis sans fin centrale | Permet de déplacer le plateau. |
| Vis sans fin horizontale | Permet de déplacer la fraise horizontalement. |
| Vis sans fin verticale | Permet de régler la profondeur de la fraise. |
| Carte de contrôle CNC | Contrôle les mouvements des trois axes et de la broche grâce au firmware GRBL. |
| Tête de broche et axe Z | Supportent l'outil de fraisage et permettent son déplacement vertical. |
| 4 bloqueurs | Maintiennent la pièce à usiner sur le plateau. |


### 1.3. Système de guidage

Le guidage manuel se fait grâce à une manette reliée à la carte de contrôle située à l'arrière de la machine. Elle permet de contrôler les déplacements de la fraise et du plateau.
![Manette CNC](assets\images\mannettes.png) 

### 1.4. Vérification du jeu mécanique

Après vérification, nous avons constaté qu'il n'y avait pas de jeu mécanique apparent au niveau des axes.

### 1.5. Dimensions de la zone de travail

Les dimensions mesurées de la zone de travail sont les suivantes :

| Axe | Mouvement | Dimension |
|---|---|---|
| X | Déplacement de gauche à droite | 30 cm |
| Y | Déplacement d'avant en arrière | 30 cm |
| Z | Distance entre le bas de la fraise et le plateau | 4,6 cm |


---

## 2. Présentation de la partie électronique

### 2.1. Vérification des connexions

Nous avons vérifié les différents branchements de la carte électronique.

| Élément | État | Fonction / Observation |
|---|---|---|
| POWER | Bien branché | Assure l'alimentation électrique de la carte. |
| RST | Bien branché | Permet normalement de réinitialiser la carte. Aucun changement visuel constaté lors du test. |
| PROBE | Non branché | La sonde de hauteur Z n'est pas utilisée. |
| RUN | Inexistant | Connecteur absent sur ce modèle. |
| HOLD | Inexistant | Connecteur absent sur ce modèle. |
| X LIMIT | Non branché | Fin de course de l'axe X non utilisée. |
| Y LIMIT | Non branché | Fin de course de l'axe Y non utilisée. |
| Z LIMIT | Non branché | Fin de course de l'axe Z non utilisée. |
| OFLINE | Bien branché | Connexion de la manette permettant le contrôle de la fraise. |
| Ventilateur | Bien branché | Assure le refroidissement de la carte électronique. Il fonctionne correctement. |

![Image](assets\images\elec1.jpg) 
---

## 3. Configuration du firmware GRBL

### 3.1. Version du firmware

La machine utilise le firmware suivant :

```text
VER:1.1f.20170801
OPT:V,15,128
```

GRBL est un logiciel de commande qui permet de contrôler les déplacements d'une machine CNC à partir de commandes numériques appelées G-code.

### 3.2. Résolution des axes – Impulsions par millimètre
![$$](assets\images\image2.png) 
Les paramètres `$100`, `$101` et `$102` définissent le nombre d'impulsions nécessaires pour déplacer chaque axe d'un millimètre.

| Paramètre | Axe | Valeur |
|---|---|---|
| $100 | X | 800 pas/mm |
| $101 | Y | 800 pas/mm |
| $102 | Z | 800 pas/mm |

Une impulsion correspond théoriquement à un déplacement de :

**1 / 800 = 0,00125 mm**, soit 1,25 micromètre.

Cette valeur dépend du nombre de pas du moteur, du micro-pas utilisé et du déplacement effectué par la vis pour un tour complet.

Exemple :

```text
(200 × 16) / 4 = 800 pas/mm
```

Avec un moteur de 200 pas par tour, un micro-pas de 1/16 et une vis avançant de 4 mm par tour.

### 3.3. Vitesse maximale des axes

| Paramètre | Axe | Valeur (mm/min) | Valeur (mm/s) |
|---|---|---:|---:|
| $110 | X | 1000 | 16,7 |
| $111 | Y | 1000 | 16,7 |
| $112 | Z | 600 | 10 |

Ces paramètres définissent la vitesse maximale de déplacement de chaque axe. Si une vitesse supérieure est demandée dans le programme G-code, GRBL la limite à ces valeurs.

### 3.4. Accélération des axes

| Paramètre | Axe | Valeur |
|---|---|---:|
| $120 | X | 30 mm/s² |
| $121 | Y | 30 mm/s² |
| $122 | Z | 30 mm/s² |

Ces valeurs permettent à la machine de démarrer et de s'arrêter progressivement. Cela limite les risques de perte de pas et rend les déplacements plus fluides.

### 3.5. Course maximale des axes

| Paramètre | Axe | Valeur |
|---|---|---:|
| $130 | X | 200 mm |
| $131 | Y | 200 mm |
| $132 | Z | 200 mm |

### 3.6. Autres paramètres importants

| Paramètre | Valeur | Signification |
|---|---|---|
| $0 | 10 µs | Durée des impulsions envoyées aux moteurs. |
| $1 | 25 ms | Temps pendant lequel les moteurs restent alimentés après un déplacement. |
| $3 | 2 | Inversion du sens de déplacement de l'axe Y. |
| $11 | 0,010 mm | Tolérance utilisée lors des changements de direction. |
| $12 | 0,002 mm | Tolérance de découpage des arcs en petits segments. |
| $13 | 0 | Affichage des positions en millimètres. |
| $30 | 1000 | Vitesse maximale de broche configurée. |
| $31 | 0 | Vitesse minimale de broche configurée. |
| $32 | 0 | Mode laser désactivé : fonctionnement en mode fraiseuse. |

### 3.7. Résumé de la configuration

- Résolution : 800 impulsions/mm sur les trois axes.
- Vitesse maximale X : 1000 mm/min.
- Vitesse maximale Y : 1000 mm/min.
- Vitesse maximale Z : 600 mm/min.
- Accélération : 30 mm/s² sur les trois axes.
- Course configurée : 200 mm par axe.
- Mode laser : désactivé.

---

 