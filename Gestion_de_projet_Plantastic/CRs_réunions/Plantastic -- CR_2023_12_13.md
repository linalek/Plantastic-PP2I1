# Ordre du jour

- attendus Enactus 
- validation nom du projet
- avancées de la partie numérique, objectifs et temps de réalisation + affectation tâches
- point sur l'évaluation du projet
- point sur la gestion de projet

Participants : tout le groupe, animée par Lina.

# Attendus Enactus
--> blason à remplir en "gros" en groupe + diaporama à compléter (les 2 premières diapos)
Remplissage du diapo, il reste à mettre les diapos en forme et au propore.
Pour la partie portant sur l'avis de nos "clients", Lancelot a fait un sondage auprès des gens pour répondre à l'avis des bénéficiaires : prise de note.
"1) Utiliseriez-vous ?
2) Si oui a quelle échelle (1: petit pot - 10: serre potager collectif)
3) Si non, pourquoi ?

--
1- oui et oui
2- pas grande grande échelle (petit appart)
3- tuto comment arroser

--
1- en cas d'utilisation
2- dodge potager collectif
3- faire un tuto sur chaque plante"

# Validation nom du projet
--> Plantastique : validé

# Avancées et définition des objectifs
--> front ? back ? BD ? qu'est ce qu'il reste à faire ? 
Lancelot : back : livrable fonctionnel : on lui donne sa zone, ses plantes, le programme va sortir a partir du milieu de la figure : planter les plantes et tourner autour du centre de la figure :
l'agglomération qui va grandir en respectant l'affinité des plantes: backtracking va tout explorer. Pb : pour decider de ou je vais planter, idée de base : tourner autour du point de départ et dire si la plante va aimer les plantes autour mais infinité de point: itération, ultra long. Solution : 
chaque cercle va donner selon une subdivision les points, en itérant uniquement sur ces points.
Pb : tres couteux en temps. Plus on ajoute de contrainte, plus l'algo va être rapide, donc améliorer les performances. Difficulté, de faire dans les délais une simulation. On peut s'arréter la niveau back (pas forcement evaluer, plus dans le projet).
Actuellement, calcul du score d'une situation : +1 contact positif et -1 quand on a un contact négatif. Semble fonctionner.
Objectifs : se connecter a la bd.
Amine : front : architecture du site de base et quadrillage de la zone du potager.
Objectifs : session : utilisateurs, admin, ajouter des plantes, changer avec bd, zone plantable qui doit donner une matrice pour Lancelot.
Lucine : front : menu, cliquer sur une plante = detail.
Objectifs : les gens peuvent ajouter une plante a la base de données --> formulaire : route que Amine va implémenter.
Lina : base de données et fonction
Objectifs : créer des fonctions bd, fonction pour avoir un resultat sous forme de dictionnaire : clé = id plante, valeurs : format dictionnaire

# Point sur l'évaluation et les mails envoyés
--> dates clés, coefficients, mails
Infos donnes : dates clés : diapo, git, soutenance, Gdp sur le drive.
gitlab : comme on a déjà un git partagé avec les commit de chacun, le mieux est de rajouter le prof.

# Gestion de projet
--> ODJ et CR des réunions/Stand-up meeting à réaliser (matrice RACI, Gantt, matrice SWOT)
Charte de projet : acte de naissance du projet.

## TODO

--> mettre en forme le diapo Enactus 
--> objectifs de chacun : 
- Lancelot : se connecter à la base de données ; 
- Amine : faire la session + matrice de la zone plantable pour Lancelot ; 
- Lucine : ajout de plantes à la base de données ; 
- Lina : focntions bases de données, type valide pour Lancelot, Gestion de projet : rédaction au propre des CR + diagramme
de Gantt et matrice RACI
--> Inviter le prof sur le git