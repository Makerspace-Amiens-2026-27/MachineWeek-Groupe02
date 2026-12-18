---
layout: home
nav_order: 1
title: Accueil
permalink: /
---


> Les guides pour prendre en main ce template sont sur le
> [site de documentation du MakerSpace](https://doc.makerspace-amiens.fr/workshops/methodologie-de-projet/).

#  Dessiner en pointillé

    Dessiner en pointillé

# Présentation du projet

## Objectif du projet

Notre projet consiste à détourner l'utilisation d'une fraiseuse CNC VEVOR 3018 pour la transformer en une machine capable de réaliser des dessins automatiquement. Pour cela, nous remplaçons la fraise habituelle par un stylo fixé sur l'axe Z de la machine.

Grâce à un programme développé en Python, nous pouvons générer du G-code qui permet de commander les déplacements des trois axes (X, Y et Z) afin de reproduire différentes formes, figures géométriques et dessins sur une feuille.

## But du projet

Le but est de découvrir le fonctionnement d'une machine CNC, de comprendre le langage G-code et d'apprendre à programmer ses déplacements pour réaliser des dessins précis et automatisés.

Ce projet nous permet également d'explorer une autre utilisation possible d'une fraiseuse CNC, en montrant qu'en changeant simplement l'outil et le programme de commande, une même machine peut répondre à différents besoins.

## Public concerné et utilité

Ce projet est destiné aux étudiants, aux personnes intéressées par la fabrication numérique et à toute personne souhaitant découvrir le fonctionnement des machines CNC.

Il permet de rendre la programmation et la fabrication numérique plus accessibles grâce à une application concrète, visuelle et facile à comprendre.

[Notre repo GitHub]({{ https://github.com/Makerspace-Amiens/template-project }}){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }


[Cliquer ici pour visualiser mon projet 3D sur Onshape](https://cad.onshape.com/documents/ef5a015edb4e7dd8cfde164c/w/d1309fc22e5323f3264e16eb/e/389dee30abe7cd579121cf44){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }


## Le projet en 3D

{% include model3d.html src="assets/models/Otto.glb" alt="Modèle 3D du robot Otto" %}

{: .a_modifier }
> Exportez votre assemblage au format **GLB** (glTF binaire) depuis Onshape
> (clic droit sur l'onglet de l'assemblage > Exporter), placez-le dans `docs/assets/models/`,
> remplacez `Otto.glb` ci-dessus par le nom de votre fichier, puis supprimez `Otto.glb`.
> Gardez le fichier sous **25 Mo**.

## Poster

![Poster du projet](assets/images/dessin.png)
![Poster du projet](assets/images/dessin1.png)
![Poster du projet](assets/images/image3.jpeg)

## Vidéo

<video src="assets/images/vidéo.mp4" controls title="Présentation du projet" style="width: 100%;"></video>

> Voir [Créer le poster et la vidéo de présentation](https://doc.makerspace-amiens.fr/workshops/methodologie-de-projet/tutorials/poster-video-presentation/).
