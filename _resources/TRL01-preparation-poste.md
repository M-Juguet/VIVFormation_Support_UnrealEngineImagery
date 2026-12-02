# TRL01 · Préparer son poste pour la formation

Initiation à Unreal Engine pour l'imagerie · Unreal Engine 5.8 · Consigne v2 du 2 décembre 2026

Cette consigne dit ce qui doit être prêt sur un poste avant le premier jour de la formation. Elle sert à deux lecteurs :
- **le formateur,** qui prépare les postes fournis par l'organisme ;
- **l'apprenant,** qui prépare son propre poste. L'équipement n'est pas fourni par VIV Formation : chaque point ci-dessous est alors à votre charge.

Comptez une demi-journée, quelques jours avant la formation : l'installation du moteur et la première ouverture des projets prennent du temps. Suivez les parties dans l'ordre, et cochez chaque case au fur et à mesure.

## 1. Le matériel

- [ ] **Windows 10 ou Windows 11,** en 64 bits.
- [ ] **Une carte graphique NVIDIA RTX,** compatible ray tracing. La formation utilise le ray tracing matériel : une carte plus ancienne fonctionne, mais l'image est moins juste.
- [ ] **Un pilote graphique à jour,** installé depuis le site du fabricant de la carte.
- [ ] **De la mémoire vive :** 32 Go sont conseillés pour Unreal Engine 5.
- [ ] **De l'espace disque, sur un SSD :** prévoyez au moins 100 Go libres. Le moteur occupe environ 40 Go ; le reste sert au cache des shaders, aux projets de la semaine et aux assets du jour 4.
- [ ] **Une souris à trois boutons et molette.** La navigation dans la vue 3D se fait avec le bouton du milieu et la molette : un pavé tactile ne suffit pas.

## 2. Le compte Epic et Fab

Les comptes sont personnels : chaque apprenant utilise le sien, du premier au dernier jour.

- [ ] **Créez votre compte Epic Games,** si vous n'en avez pas, sur le site d'Epic Games. Gardez votre identifiant et votre mot de passe pour le jour 1.
- [ ] **Connectez-vous au lanceur Epic Games** (*Epic Games Launcher*) avec ce compte.
- [ ] **Testez Fab avant le jour 1.** Fab est la bibliothèque d'assets d'Epic Games, utilisée au jour 4 pour le décor d'un parc. Connectez-vous à fab.com avec votre compte Epic, puis vérifiez que votre nom apparaît bien en haut de la page.

Sur un poste de l'organisme, le formateur installe le lanceur ; chaque apprenant s'y connecte avec son propre compte au jour 1. Le formateur rappelle à chacun, avant la formation, de créer son compte et de tester Fab.

## 3. Installer Unreal Engine 5.8

- [ ] **Installez le lanceur Epic Games,** depuis le site d'Epic Games.
- [ ] **Installez Unreal Engine 5.8.** Dans le lanceur, onglet *Unreal Engine*, page *Library*, ajoutez une version du moteur et choisissez la 5.8.
- [ ] **Vérifiez les options d'installation.** Gardez les composants proposés par défaut, en particulier les modèles de projet (*Templates and Feature Packs*) : la préparation crée un projet à partir du modèle *Photo Studio*. Les symboles de débogage (*Editor symbols for debugging*) sont inutiles et volumineux : ne les cochez pas.
- [ ] **Lancez Unreal Engine 5.8 une première fois.** Dans la page *Library*, cliquez sur *Launch* sous la version 5.8. Le navigateur de projets s'ouvre : c'est le signe que l'installation est complète. Vous en avez besoin pour la partie 5.

Si une version plus récente est installée sur le poste, gardez aussi la 5.8 : les captures et les libellés du support correspondent à cette version.

## 4. Les dossiers de travail

Tout le travail de la semaine se range sous un seul dossier, `C:\TRL01\`, **hors de OneDrive** et de tout dossier synchronisé. Un projet Unreal Engine contient des milliers de fichiers aux noms parfois longs : un chemin court évite des erreurs difficiles à comprendre.

- [ ] Créez le dossier `C:\TRL01\Projets\`, qui recevra les deux projets de la formation.
- [ ] Créez le dossier `C:\TRL01\Exercices\`, et dedans six dossiers : `ch1`, `ch2`, `ch3`, `ch4`, `ch5` et `ch6`. Ils recevront les fichiers d'exercice de chaque chapitre, téléchargés en séance.

Ces chemins ne changent plus de la semaine : certains imports retrouvent leur fichier source par son chemin.

## 5. Le projet `TRL01_PhotoStudio`

Ce projet, créé depuis un modèle d'Epic Games, fournit deux éléments de la semaine : la voiture d'appoint, la ConceptCar, dès la partie 6, et un fond de studio arrondi, que vous récupérerez au jour 1.

- [ ] Dans le navigateur de projets d'Unreal Engine 5.8, cliquez sur la catégorie *Automotive Product Design & Manufacturing*.
- [ ] Sélectionnez le modèle *Photo Studio*.
- [ ] Dans *Project Location*, choisissez `C:\TRL01\Projets`.
- [ ] Dans *Project Name*, tapez `TRL01_PhotoStudio`, sans espace ni accent.
- [ ] Cliquez sur *Create*.
- [ ] **Attendez la fin de la première ouverture.** Unreal Engine prépare les shaders, les petits programmes que la carte graphique exécute pour chaque matériau. Une notification, en bas à droite de l'éditeur, compte ceux qui restent. Attendez qu'elle disparaisse.
- [ ] **Fermez l'éditeur.** Gardez ce projet sur le poste toute la semaine.

## 6. Le projet de base `TRL01_Imagerie`

C'est le projet de la semaine, préparé par le formateur : un plateau de prise de vue, avec un mur courbe, un sol et un éclairage par image. Il est livré sans la voiture, qui est un contenu d'Epic Games : vous la copiez depuis `TRL01_PhotoStudio`.

- [ ] **Téléchargez `TRL01_ch1_projet.zip`** depuis la page des fichiers d'exercice de la formation :
  `https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch1_projet.zip`
- [ ] **Extrayez-le dans `C:\TRL01\Projets\`.** Clic droit sur l'archive, *Extraire tout...*, puis remplacez le dossier de destination proposé par `C:\TRL01\Projets`. Vous devez obtenir le fichier `C:\TRL01\Projets\TRL01_Imagerie\TRL01_Imagerie.uproject`, sans dossier intermédiaire.
- [ ] **Copiez la ConceptCar, éditeur fermé.** Dans l'Explorateur Windows, copiez le dossier `C:\TRL01\Projets\TRL01_PhotoStudio\Content\ConceptCar\`, puis collez-le dans `C:\TRL01\Projets\TRL01_Imagerie\Content\`. Vous obtenez `TRL01_Imagerie\Content\ConceptCar\`, au même niveau que le dossier `TRL01`.
- [ ] **Ouvrez `TRL01_Imagerie` une première fois.** Dans le lanceur, page *Library*, liste *My Projects*, ou par un double-clic sur `TRL01_Imagerie.uproject`. Si Windows demande avec quelle version l'ouvrir, choisissez Unreal Engine 5.8.
- [ ] **Attendez la fin de la compilation des shaders.** Elle est plus longue que pour `TRL01_PhotoStudio` : le projet utilise la nouvelle architecture des matériaux d'Unreal Engine, Substrate. Laissez l'éditeur ouvert jusqu'à ce que la notification disparaisse.
- [ ] **Vérifiez que la ConceptCar est visible sur le plateau,** devant le mur courbe. Si elle manque, ou si un message signale des assets introuvables, fermez l'éditeur, vérifiez l'emplacement du dossier `ConceptCar`, puis rouvrez le projet.
- [ ] **Fermez l'éditeur sans rien modifier.** N'activez aucun plugin et ne changez aucun réglage : ce sont des gestes du jour 1.

Cette copie de dossier, éditeur fermé, est un cas à part : un dossier complet, recopié au même chemin. Pendant la formation, on ne déplace jamais un asset dans l'Explorateur Windows.

## 7. Les logiciels d'appoint

Ces logiciels gratuits servent à ouvrir les fichiers de la semaine et à regarder vos images :
- [ ] **Installez 7-Zip,** gratuit, depuis le site 7-zip.org. À partir du jour 2, les fichiers de la voiture de mise en situation, une Toyota Yaris, arrivent en archives `.7z` protégées par un mot de passe : l'Explorateur de Windows ne sait pas les ouvrir. Le mot de passe est donné en séance : il n'y a rien d'autre à faire avant le jour 1.
- [ ] **Pour lire une image EXR,** le format des rendus en couches du jour 5 : DJV ou Blender. Installez Blender si vous voulez faire le défi du détourage du jour 5 : il se fait dans son compositeur, et DJV ne suffit pas.
- [ ] **Pour retoucher une image, en option :** Affinity, qui est gratuit mais demande un compte Canva pour être téléchargé et activé, ou GIMP 3, qui ne demande aucun compte. Photoshop convient aussi s'il est déjà installé. Seul un défi facultatif du jour 5, la création de votre propre table de couleurs (LUT), en a besoin.

Un lecteur de vidéos MP4 est nécessaire aussi : celui de Windows suffit.

## 8. Le clavier

- [ ] **Rien à faire avant le jour 1.** La formation se déroule sur des claviers AZERTY. Unreal Engine pense ses raccourcis de navigation pour un clavier QWERTY : vous les réaffecterez tous ensemble, au jour 1, en quelques minutes.

## 9. Vos propres données (facultatif)

- [ ] **Vous travaillez avec CATIA ?** Apportez un fichier d'essai **non confidentiel**, sur une clé USB : une pièce ou un petit assemblage en `.CATPart`, `.CATProduct` ou STEP. Le jour 2, vous pourrez l'importer dans Unreal Engine et voir comment il se comporte.
- [ ] **Vous travaillez avec Alias ?** Prévenez le formateur avant la formation. Le plus simple : exportez votre fichier d'essai **non confidentiel** en STEP depuis Alias ; il s'importera le jour 2 comme les autres données CAO. Le fichier `.wire` lui-même ne s'importe que sur un poste où Alias est installé.
- [ ] Dans tous les cas, ne prenez jamais un fichier client ou couvert par un secret industriel.

## 10. Ce qu'il ne faut pas faire avant le jour 1

- [ ] **Ne modifiez pas le projet `TRL01_Imagerie`** : n'activez aucun plugin, ne changez aucun réglage, ne déplacez rien. Le jour 1 le configure pas à pas, avec le groupe.
- [ ] **Ne téléchargez pas les autres fichiers d'exercice.** Ils se téléchargent en séance, chapitre par chapitre, depuis l'application du support.
- [ ] **Ne renommez ni ne déplacez les deux projets.** Ils restent dans `C:\TRL01\Projets\` toute la semaine.

## 11. Pour le formateur : les postes de l'organisme

En plus des parties 1 à 10, sur chaque poste fourni par l'organisme :
- [ ] **Les sessions Windows :** chaque apprenant retrouve le même poste et la même session toute la semaine. Les préférences de l'éditeur, dont la réaffectation du clavier, sont enregistrées dans la session.
- [ ] **La galerie du dernier jour :** un dossier partagé `Galerie_TRL01`, accessible en écriture depuis tous les postes. À défaut, une clé USB circulera.
- [ ] **Votre poste de démonstration :** les mêmes préparations, et l'interface d'Unreal Engine agrandie pour le vidéoprojecteur.

## Récapitulatif

Avant le jour 1, sur chaque poste :
- [ ] une carte RTX avec un pilote à jour, 100 Go libres sur un SSD, une souris à trois boutons ;
- [ ] un compte Epic personnel, connecté au lanceur, et une connexion à fab.com testée ;
- [ ] Unreal Engine 5.8 installé avec les modèles de projet, et lancé une fois ;
- [ ] les dossiers `C:\TRL01\Projets\` et `C:\TRL01\Exercices\ch1\` à `ch6\`, hors OneDrive ;
- [ ] le projet `TRL01_PhotoStudio`, ouvert une fois jusqu'au bout ;
- [ ] le projet `TRL01_Imagerie` extrait dans `C:\TRL01\Projets\`, avec le dossier `ConceptCar` copié, ouvert une fois jusqu'au bout, la ConceptCar visible sur le plateau ;
- [ ] 7-Zip ; DJV ou Blender, Blender pour le défi du détourage ; en option, Affinity (compte Canva gratuit) ou GIMP 3 ;
- [ ] pour les utilisateurs de CATIA, un fichier d'essai non confidentiel ; pour ceux d'Alias, le formateur prévenu et le fichier exporté en STEP ;
- [ ] aucun réglage modifié dans `TRL01_Imagerie`, aucun autre fichier d'exercice téléchargé.
