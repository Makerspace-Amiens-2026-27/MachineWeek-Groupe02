---
layout: default
nav_order: 2
title: Objectifs du projet
---


# Objectifs du projet

## Contexte

Ce projet est réalisé dans le cadre de notre formation à UniLaSalle. Il consiste à transformer une fraiseuse CNC VEVOR 3018 en une machine de dessin. Pour cela, nous remplaçons l'outil de fraisage par un feutre fixé sur l'axe Z.

Au départ, notre objectif était de reproduire l'étoile du logo UniLaSalle. Cependant, nous avons décidé de faire évoluer le projet pour réaliser un logo commun représentant UniLaSalle Amiens, UniLaSalle Beauvais et notre groupe.

## Problème et public cible

Le projet cherche à proposer une solution permettant de transformer automatiquement une image en un dessin composé de pointillés, à l'aide d'une machine CNC.

Le système s'adresse principalement aux membres de notre groupe et aux utilisateurs souhaitant réaliser un dessin à partir d'une image, sans avoir à déplacer manuellement le feutre.

La machine doit pouvoir reproduire le dessin sur une feuille de papier, avec des points correctement positionnés et suffisamment réguliers pour que le résultat soit reconnaissable.

## Cahier des charges

### Que doit faire exactement la machine ?

La machine doit réaliser automatiquement un dessin en pointillé à l'aide d'un feutre. Elle doit se déplacer sur les trois axes X, Y et Z en suivant les coordonnées définies dans un programme G-code.

À chaque position, le feutre doit descendre pour marquer la feuille, puis se relever avant de passer au point suivant.

### À combien d'endroits et comment ces endroits sont-ils disposés ?

Le dessin final comporte 3 444 pointillés répartis sur une surface de travail de 150 × 150 mm.

Chaque point possède une position définie par des coordonnées X et Y dans le programme G-code. L'espacement entre les points doit être suffisamment régulier pour permettre de reproduire correctement le logo.

### Avec quelle précision ?

La machine doit reproduire notre logo commun sur une feuille de papier.

Le dessin doit respecter les dimensions prévues de 150 × 150 mm et conserver les différents éléments du logo. Les points doivent être placés avec une précision suffisante pour que le dessin final reste fidèle au modèle original.

### Dans quel ordre et avec quelles pauses ?

La machine doit suivre les coordonnées enregistrées dans le programme G-code.

Elle se déplace vers une position, descend le feutre pour déposer un point, puis le relève avant de rejoindre la position suivante. Une courte pause peut être ajoutée pour garantir que chaque point soit correctement marqué.

### En combien de temps ?

Compte tenu des dimensions du logo et de ses 3 444 pointillés, le temps de réalisation est estimé entre 1 h 30 et 2 h.

### À quoi verra-t-on vendredi que le résultat est atteint ?

L'objectif sera atteint si la machine arrive à exécuter le programme G-code sans blocage ni erreur importante de déplacement.

Le dessin final devra être reconnaissable, respecter les dimensions prévues et présenter des pointillés correctement positionnés et suffisamment réguliers.

### Comment empêcher la feuille de bouger ?

La feuille sera placée sur une planche en bois, puis maintenue sur le plateau de la machine à l'aide des attaches disponibles. Cela permettra de limiter les déplacements du papier pendant le dessin.

## Évolution du projet

![Premier dessin du projet](../assets/images/dessin.png)

![Évolution du dessin](../assets/images/dessin1.png)

Nous avons décidé de faire évoluer notre projet, car nous souhaitions aller plus loin que la simple réalisation de l'étoile UniLaSalle.

Nous avons donc conçu un nouveau logo qui représente nos deux écoles, UniLaSalle Amiens et UniLaSalle Beauvais, ainsi que l'ensemble de notre groupe. Ce logo symbolise notre collaboration et notre volonté de réunir les deux établissements autour d'une réalisation commune. Il reprend également différentes références aux sites et aux matériaux utilisés pendant le projet.

Cette évolution a entraîné une modification des dimensions de notre réalisation. Nous sommes passés d'un dessin de 10 × 10 cm à une surface de travail de 150 × 150 mm.

Notre nouveau logo comporte désormais 3 444 pointillés, ce qui représente une augmentation importante par rapport au projet initial.

Enfin, compte tenu des dimensions du logo et du nombre de points à réaliser, nous estimons le temps de fabrication entre 1 h 30 et 2 h.


| Fonction | Critère | Niveau attendu | Flexibilité |
|---|---|---|---|
| FP1 : reproduire le logo du groupe | Dimensions du dessin | 150 × 150 mm maximum | F0 |
| FP2 : réaliser le dessin en pointillés | Nombre de points à réaliser | 3 444 pointillés | F0 |
| FP3 : positionner correctement les points | Précision de positionnement | ± 0,5 mm (objectif à vérifier) | F1 |
| FP4 : réaliser automatiquement le dessin | Exécution du programme G-code | Réalisation complète sans intervention manuelle | F0 |
| FP5 : contrôler le feutre | Déplacement de l'axe Z | Descente pour marquer la feuille et remontée entre deux points | F0 |
| FC1 : s'adapter à la machine existante | Axes de déplacement | Utilisation des 3 axes X, Y et Z de la VEVOR 3018 | F0 |
| FC2 : s'adapter au support | Format du papier | Feuille A4 | F0 |
| FC3 : maintenir le papier immobile | Fixation de la feuille | Planche en bois et attaches du plateau | F0 |
| FC4 : respecter le temps de réalisation | Durée totale du dessin | Entre 1 h 30 et 2 h | F1 |
| FC5 : utiliser un outil de dessin | Type d'outil | Feutre fixé sur la broche de la machine | F0 |