---
layout: default
nav_order: 7
title: Tests et résultats
---


# Tests et résultats

Cette page présente les différents essais réalisés sur notre machine CNC VEVOR 3018, après sa transformation en machine de dessin. Ces tests nous ont permis d'identifier certains problèmes et d'apporter des modifications afin d'améliorer le fonctionnement de notre système.

## Synthèse

| Critère | Attendu | Résultat obtenu | Validé |
|---|---|---|---|
| Dimensions du dessin | Dessin réalisable sur une surface de 150 × 150 mm | Premier essai en 170 × 170 mm trop grand pour la machine | ❌ |
| Déplacement de la machine | Atteindre toutes les coordonnées du G-code | La machine n'a pas réussi à atteindre tous les points | ❌ |
| Maintien du feutre | Feutre correctement fixé pendant le dessin | L'élastique du porte-feutre final ne tenait pas suffisamment bien | ❌ |
| Réalisation des pointillés | Déposer des points réguliers sur la feuille | Dessin partiellement réalisé | ⚠️ |

## Test 1 : Dimensions et déplacements de la machine

**Critère visé :** réaliser le dessin complet sur une surface de 150 × 150 mm maximum.

**Méthode :**

Nous avons commencé par lancer un premier dessin avec des dimensions de 17 × 17 cm. Le programme G-code contenait les coordonnées de tous les points à réaliser.

Nous avons observé le comportement de la machine pendant l'exécution du programme afin de vérifier si elle arrivait à atteindre toutes les positions demandées.

**Conditions :**

- Machine utilisée : fraiseuse CNC VEVOR 3018.
- Outil : feutre fixé sur l'axe Z.
- Dimensions du dessin : 170 × 170 mm.
- Dessin réalisé à partir d'un programme G-code.

**Résultat :**

Lors du lancement du programme, nous avons constaté que la machine n'arrivait pas à réaliser le dessin complet. Les dimensions de 17 × 17 cm étaient trop importantes pour les possibilités de déplacement de notre machine.

La machine rencontrait des difficultés pour atteindre certaines coordonnées et ne pouvait donc pas réaliser l'ensemble des points prévus.

**Conclusion :**

Ce premier essai nous a permis de constater que nous devions réduire les dimensions du dessin pour les adapter à la zone de travail réellement disponible sur la CNC.

Nous avons donc décidé de travailler avec une surface de 150 × 150 mm afin de permettre à la machine de réaliser l'ensemble des déplacements.

### Photo du premier résultat

![Résultat du premier essai de dessin](assets/images/image3.jpeg)
![Résultat du premier essai de dessin](assets/images/dessin1.png)

*Photo du dessin obtenu lors du premier essai en 17 × 17 cm.*

## Test 2 : Maintien du feutre sur le porte-feutre

**Critère visé :** maintenir correctement le feutre pendant toute la durée du dessin.

**Méthode :**

Nous avons installé le porte-feutre final sur la machine, avec un système de maintien utilisant un élastique. Nous avons ensuite observé son comportement pendant les déplacements de la machine et les mouvements de montée et de descente de l'axe Z.

**Conditions :**

- Porte-feutre final installé sur la broche.
- Feutre maintenu à l'aide d'un élastique.
- Déplacements réalisés avec les axes X, Y et Z.

**Résultat :**

Pendant les essais, nous avons constaté que l'élastique ne maintenait pas suffisamment bien le feutre dans le porte-feutre final.

Le feutre risquait donc de bouger pendant les déplacements de la machine, ce qui pouvait entraîner un manque de précision dans le positionnement des points et dans le résultat final du dessin.


![Résultat du premier essai de porte feutre](assets/images/portef.jpeg)
<video src="assets/images/vidéo_feutre.mp4" controls title="Présentation du projet" style="width: 100%;"></video>

**Conclusion :**

Le système de maintien du feutre doit être amélioré afin d'assurer une meilleure stabilité pendant toute la réalisation du dessin.

## Bilan des essais

Les premiers essais nous ont permis d'identifier deux problèmes principaux.

Le premier concerne les dimensions du dessin. Une surface de 17 × 17 cm était trop importante pour permettre à la machine d'atteindre toutes les coordonnées du programme G-code. Nous avons donc réduit la surface de travail à 150 × 150 mm.

Le deuxième problème concerne le porte-feutre. L'élastique utilisé dans notre montage final ne maintenait pas suffisamment bien le feutre. Une amélioration de ce système est donc nécessaire pour garantir une meilleure précision.

Malgré ces difficultés, ces essais nous ont permis de mieux comprendre les limites de notre machine et d'adapter notre réalisation pour obtenir un dessin complet et plus régulier.
