---
layout: default
nav_order: 4
title: Études et choix techniques
---


# Études et choix techniques

Cette page présente les différentes solutions étudiées pour transformer notre fraiseuse CNC VEVOR 3018 en machine de dessin. Nous expliquons les tests réalisés, les choix techniques retenus et les raisons qui nous ont conduits à ces décisions.

## Recherche de l'existant

Avant de commencer la réalisation, nous avons étudié le fonctionnement d'une fraiseuse CNC et les possibilités de la transformer en machine de dessin.

Nous nous sommes notamment intéressés aux machines de dessin utilisant un stylo ou un feutre à la place d'une fraise. Ces machines permettent de reproduire automatiquement des images à partir de coordonnées définies dans un programme.

| Solution étudiée | Source | Avantages | Inconvénients | Ce qu'on retient |
|---|---|---|---|---|
| Utilisation d'une fraiseuse CNC avec un feutre | Projets de machines CNC de dessin | Réutilisation d'une machine existante, déplacements précis | Nécessite une adaptation de l'outil | Solution retenue pour notre projet |
| Fixation du feutre sur l'axe Z | Projets de machines de dessin | Permet de contrôler la montée et la descente du feutre | Nécessite une fixation adaptée | Utilisation de l'axe Z pour déposer les points |
| Dessin à partir d'un programme G-code | Documentation CNC | Déplacements automatisés et précis | Nécessite de préparer les coordonnées | Solution retenue pour piloter la machine |
| Déplacement manuel du feutre | Solution manuelle | Simple à mettre en œuvre | Lent et manque de régularité | Écarté au profit de l'automatisation |
| Impression avec une imprimante classique | Produit du commerce | Résultat rapide et précis | Ne permet pas de réutiliser notre CNC | Non retenu, car hors objectif du projet |

## Pré-étude de faisabilité

Plusieurs points techniques devaient être vérifiés avant de lancer la réalisation complète du dessin.

**1. Adaptation de la machine**

Nous avons étudié la possibilité de remplacer la fraise par un feutre fixé sur la broche de la VEVOR 3018. L'objectif était de pouvoir utiliser les déplacements existants de la machine sans modifier complètement sa structure.

**2. Contrôle de l'axe Z**

Nous avons vérifié que l'axe Z pouvait être utilisé pour faire descendre le feutre jusqu'à la feuille, puis le relever entre deux points.

Nous avons retenu deux positions :
- Z0 : feutre en contact avec la feuille.
- Z3 : feutre relevé pour permettre le déplacement sans tracer.

**3. Génération du G-code**

Nous avons travaillé sur la génération d'un programme G-code permettant de définir les coordonnées de chaque point du logo.

Le programme doit commander les déplacements sur les axes X et Y, ainsi que les mouvements de montée et de descente de l'axe Z.

**4. Dimensions du dessin**

Nous avons effectué des essais pour vérifier que le dessin pouvait tenir sur une surface de 150 × 150 mm, avec une origine placée au centre de la feuille.

**5. Temps de réalisation**

Le nombre important de points (3 444) entraîne un temps de réalisation relativement long. Nous avons donc pris en compte la vitesse de déplacement et le temps nécessaire pour déposer chaque point.

## Choix techniques

### Choix 1 : Utilisation de la fraiseuse CNC VEVOR 3018

**Contexte :**

Nous disposions d'une fraiseuse CNC VEVOR 3018 que nous souhaitions transformer en machine de dessin, sans construire une nouvelle machine.

**Options envisagées :**
- Construire une machine de dessin indépendante.
- Utiliser une imprimante classique.
- Adapter la fraiseuse CNC existante.

**Choix retenu et pourquoi :**

Nous avons choisi de conserver la VEVOR 3018. Elle possède déjà trois axes motorisés (X, Y et Z), ce qui permet de contrôler les déplacements du feutre et de réaliser le dessin automatiquement.

**Compromis acceptés :**

Nous devons adapter la fixation de l'outil et préparer un programme G-code spécifique. En revanche, nous évitons de concevoir et fabriquer une machine complète.

### Choix 2 : Utilisation d'un feutre à la place de la fraise

**Contexte :**

La machine est initialement conçue pour réaliser des opérations de fraisage. Notre objectif étant de dessiner sur une feuille de papier, il fallait remplacer l'outil de coupe.

**Options envisagées :**
- Utiliser un crayon.
- Utiliser un stylo.
- Utiliser un feutre.

**Choix retenu et pourquoi :**

Nous avons choisi d'utiliser un feutre fixé sur la broche de la machine. Il permet de déposer des points visibles sur la feuille et convient à notre objectif de réalisation d'un dessin en pointillés.

**Compromis acceptés :**

Le feutre doit être correctement maintenu et positionné pour éviter les déplacements ou les variations de pression pendant le dessin.

### Choix 3 : Commande du feutre avec l'axe Z

**Contexte :**

Pour réaliser un dessin en pointillés, le feutre doit toucher la feuille uniquement lorsqu'un point doit être réalisé.

**Options envisagées :**
- Lever et descendre manuellement le feutre.
- Utiliser un système mécanique indépendant.
- Utiliser directement l'axe Z de la CNC.

**Choix retenu et pourquoi :**

Nous avons choisi d'utiliser l'axe Z existant. Le programme G-code commande automatiquement la descente du feutre à Z0 pour marquer la feuille, puis sa remontée à Z3 avant le déplacement vers le point suivant.

**Compromis acceptés :**

La position Z0 doit être correctement réglée pour que le feutre marque la feuille sans exercer une pression trop importante.

### Choix 4 : Réalisation du dessin en pointillés

**Contexte :**

Notre objectif est de reproduire un logo commun représentant UniLaSalle Amiens, UniLaSalle Beauvais et notre groupe.

**Options envisagées :**
- Réaliser un dessin avec des traits continus.
- Réaliser un dessin constitué de points.
- Réaliser un dessin en combinant traits et points.

**Choix retenu et pourquoi :**

Nous avons choisi une représentation en pointillés. Cette méthode permet de définir précisément chaque position du feutre et de contrôler individuellement la réalisation de chaque point.

Notre dessin final comporte 3 444 pointillés répartis sur une surface de 150 × 150 mm.

**Compromis acceptés :**

Le nombre important de points augmente considérablement le temps de réalisation, estimé entre 1 h 30 et 2 h.

### Choix 5 : Maintien de la feuille

**Contexte :**

La feuille doit rester immobile pendant toute la durée du dessin afin d'éviter les décalages entre les points.

**Options envisagées :**
- Fixer directement la feuille sur le plateau.
- Utiliser une planche intermédiaire.
- Utiliser un système de fixation indépendant.

**Choix retenu et pourquoi :**

Nous avons choisi de placer la feuille sur une planche en bois, maintenue sur le plateau de la CNC à l'aide des attaches disponibles.

Cette solution permet de stabiliser le support pendant les déplacements de la machine.

**Compromis acceptés :**

La feuille doit être correctement positionnée et fixée avant chaque lancement du programme.

## Conclusion

Les choix techniques réalisés nous permettent de conserver la structure de la fraiseuse CNC VEVOR 3018 tout en l'adaptant à notre objectif de dessin automatique.

L'utilisation d'un feutre commandé par l'axe Z et d'un programme G-code permet de réaliser notre logo sous forme de 3 444 pointillés, sur une surface de 150 × 150 mm.

Les principaux points de vigilance restent la fixation du feutre, le réglage de la hauteur de l'axe Z, la précision des déplacements et le maintien de la feuille pendant toute la réalisation.
