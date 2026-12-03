# Piloter Unreal Engine 5.8 depuis Claude Code : base de connaissances

Ce que nous avons établi par nos propres essais, pour piloter l'éditeur d'Unreal Engine par le MCP d'Epic et par Python. Le journal chronologique est dans [journal_unreal.md](journal_unreal.md).

Les valeurs ont été relevées sur UE 5.8.4, sous Windows 11, avec une carte RTX.

## 1. La mise en place

**Dans le projet, par le formateur :**
1. *Edit > Plugins* : activer **Unreal MCP** (plugin expérimental `ModelContextProtocol`) et **All Toolsets** (il active toutes les boîtes à outils d'Epic, comme Epic le recommande). Redémarrer.
2. *Editor Preferences > General > Model Context Protocol* : *Server Url Path* `/mcp`, *Server Port Number* `8000`, cocher *Auto Start Server*. Ces réglages sont propres à l'utilisateur : `Saved/Config/WindowsEditor/EditorPerProjectUserSettings.ini`, section `[/Script/ModelContextProtocolEngine.ModelContextProtocolSettings]`.
3. Facultatif : dans la console de l'éditeur, `ModelContextProtocol.GenerateClientConfig ClaudeCode` écrit un `.mcp.json` **dans le dossier du projet Unreal** (moteur installé par le lanceur). Il ne sert qu'à une session de Claude Code ouverte dans ce dossier.

**Le Python à distance,** éditeur fermé, dans `Config/DefaultEngine.ini` du projet :

```ini
[/Script/PythonScriptPlugin.PythonScriptPluginSettings]
bRemoteExecution=True
RemoteExecutionMulticastBindAddress=127.0.0.1
RemoteExecutionMulticastTtl=0
```

Le plugin *Python Editor Script Plugin* doit être actif (il l'est dans le modèle *MFG Blank*).

**Ouvrir l'éditeur et attendre le serveur :**
- lancer `C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe "<projet>.uproject"` en arrière-plan ;
- attendre que `http://127.0.0.1:8000/mcp` réponde (un POST vide renvoie HTTP 400 dès que le serveur écoute) : une trentaine de secondes, shaders déjà compilés.

**Avant d'emballer un projet pour des apprenants,** tout retirer : les deux plugins dans le `.uproject`, la section Python de `DefaultEngine.ini`, le `.mcp.json`.

## 2. Les deux canaux

| | Le MCP d'Epic | Le Python à distance |
|---|---|---|
| Script | `tool/production/ue_mcp.py` | `tool/production/ue_python.py` |
| Transport | HTTP local, JSON-RPC, `http://127.0.0.1:8000/mcp` | Découverte UDP multicast 239.0.0.1:6766 sur 127.0.0.1, puis TCP ; client d'Epic `remote_execution.py` |
| Atouts | Pilote l'**interface** (clics, menus, fenêtres) et **capture** la vue 3D et les fenêtres en pleine définition | Toute l'API Python d'Unreal : assets, niveaux, réglages, imports, rendus |
| Limites | Outils de haut niveau seulement ; son bac à sable Python n'a pas accès à `unreal` | Ne voit pas l'interface |

On les combine : le Python construit, le MCP montre et capture.

**Utilisation :**

```powershell
python -I tool/production/ue_mcp.py outils
python -I tool/production/ue_mcp.py appel list_toolsets
python -I tool/production/ue_mcp.py appel call_tool "@arguments.json" --images dossier
python -I tool/production/ue_python.py -c "import unreal; print(unreal.SystemLibrary.get_engine_version())"
python -I tool/production/ue_python.py script.py
```

## 3. Le MCP : ce qu'il faut savoir

- **Recherche d'outils active** (*Enable Tool Search*, par défaut) : le serveur n'expose que trois outils, `list_toolsets`, `describe_toolset` et `call_tool`. On appelle un outil par `call_tool` avec `{"toolset_name": "...", "tool_name": "...", "arguments": {...}}`, `tool_name` sans le préfixe de la boîte.
- **Les paramètres sont souvent tous obligatoires,** même ceux qui ont une valeur par défaut dans le schéma : l'outil répond « input param X is required » ou « needs a default value ». Il faut tout passer.
- **Les images** reviennent dans `structuredContent.returnValue` sous la forme `{mimeType, data}` en base64. `ue_mcp.py` les enregistre en PNG.
- **Les boîtes utiles à la production :**
  - `EditorToolset.EditorAppToolset` : CVar, caméra de la vue, sélection, Content Browser, éditeurs d'assets, captures ;
  - `SlateInspectorToolset.SlateInspectorToolset` : l'interface, façon Playwright : fenêtres, arbre des widgets, clic, saisie, survol, glisser, capture ;
  - `editor_toolset.toolsets.scene.SceneTools`, `actor.ActorTools`, `asset.AssetTools`, `object.ObjectTools`, `material.MaterialTools`, `material_instance.MaterialInstanceTools`, `texture.TextureTools`, `static_mesh.StaticMeshTools` ;
  - `ConfigSettingsToolset.ConfigSettingsToolset` : les réglages du projet et de l'éditeur ;
  - `animation_toolset.toolsets.sequencer.SequencerTools` et ses voisines : le Sequencer ;
  - `FabToolset.FabToolset` : chercher et installer depuis Fab avec le compte de l'utilisateur ;
  - `AutomationTestToolset.AutomationTestToolset` : les tests d'automatisation.

## 4. Les recettes qui marchent

**Lire un réglage de rendu :** `EditorAppToolset.SearchCVars` avec `{"name": "r.Substrate"}` ; la valeur est dans `returnValue[<nom>].value`.

**Capturer la vue 3D en pleine définition :** `EditorAppToolset.GetCameraTransform`, puis `CaptureViewport` avec :

```json
{"captureTransform": <la transformation lue>,
 "annotations": {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0,
                 "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0},
 "bShowUI": false}
```

Le PNG a la taille réelle de la vue (3056 × 1809 sur ce poste). Avec `gridSpacing` et `maxLabelDistance`, la capture porte une grille et le nom des acteurs, utile pour se repérer.

**Capturer une fenêtre de l'éditeur en pleine définition :** `SlateInspectorToolset.Screenshot` avec `{"ref": "w1"}` (la fenêtre principale) : 3840 × 2064 sur ce poste. Préférer cet outil à `CaptureEditorImage`, qui réduit l'image à 1280 px de large.

**Ouvrir un menu, le capturer, le refermer :**
1. `Windows` avec `{"action": "list", "index": -1}` : la liste des fenêtres ;
2. `Observe` puis `Snapshot` avec `{"ref": "w1", "maxDepth": 40}` : l'arbre de la fenêtre principale, où chaque widget a sa référence, par exemple `button "File" [ref=b35]` ;
3. `Click` avec `{"ref": "b35", "button": "left", "doubleClick": false, "modifiers": {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false}}` ;
4. `Screenshot` avec `{"ref": ""}` : le menu ouvert, seul et net (c'est une fenêtre à part) ;
5. `Windows` avec `{"action": "close", "index": <la fenêtre du menu>}` pour le refermer. `PressKey` « Escape » ne l'a pas refermé.

Pour montrer un menu dans son contexte, on compose avec Pillow la capture du menu sur celle de la fenêtre, aux positions données par `Snapshot`.

**Fermer une fenêtre parasite** (le *Message Log* à l'ouverture, par exemple) : `Windows` avec `{"action": "close", "index": n}`.

**Créer, déplacer et supprimer un acteur (Python) :**

```python
import unreal
acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
cube = acteurs.spawn_actor_from_object(unreal.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(0, 0, 100))
cube.set_actor_label('Essai')
cube.set_actor_location(unreal.Vector(200, 0, 100), False, False)
acteurs.destroy_actor(cube)
```

Le monde de l'éditeur : `unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()` (`EditorLevelLibrary` est déprécié).

**Capturer ce que voit une caméra du niveau :** `unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).pilot_level_actor(camera)`, attendre une seconde, puis `CaptureViewport` avec la transformation lue par `GetCameraTransform` : la capture prend le champ de la caméra. `eject_pilot_level_actor()` pour sortir. `editor_set_game_view(True)` masque les icônes des acteurs.

**Mesurer une distance dans la scène :** `unreal.SystemLibrary.line_trace_single(monde, depart, fin, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [], unreal.DrawDebugTrace.NONE, True)` ; la distance est `coup.to_tuple()[3]`.

**Migrer des assets d'un projet à l'autre sans boîte de dialogue,** depuis l'éditeur du projet source, le projet cible fermé :

```python
options = unreal.MigrationOptions()
options.set_editor_property("prompt", False)
unreal.AssetToolsHelpers.get_asset_tools().migrate_packages(["/Game/Dossier/Asset"], r"C:\...\ProjetCible\Content", options)
```

Les dépendances suivent, sous le même chemin.

**Renommer ou déplacer un asset :** `unreal.EditorAssetLibrary.rename_asset(source, cible)` ; s'il n'est référencé nulle part, aucun redirecteur ne reste. Puis `EditorAssetLibrary.save_directory('/Game/...', only_if_is_dirty=True, recursive=True)`.

**Fermer l'éditeur sans boîte de dialogue :** `unreal.EditorLoadingAndSavingUtils.new_blank_map(False)` abandonne le niveau modifié ; vérifier que `get_dirty_map_packages()` et `get_dirty_content_packages()` sont vides (sinon enregistrer ou abandonner), puis `unreal.SystemLibrary.quit_editor()`.

**Faire tourner deux éditeurs à la fois** (le projet de travail et une copie de lecture d'un autre projet) : `tool/production/activer_pilotage.py <projet.uproject> --port 8001` donne un autre port au MCP de la copie ; `ue_mcp.py --port 8001` et `ue_python.py --projet <nom>` visent le bon éditeur. Pour lire un projet sans y écrire, on travaille sur une copie de `Config`, `Content` et du `.uproject`.

**Importer des textures et les régler :** `unreal.AssetImportTask` (`filename`, `destination_path`, `automated=True`, `replace_existing=True`), `AssetToolsHelpers.get_asset_tools().import_asset_tasks([...])` ; puis, sur chaque texture, `compression_settings` (`TC_NORMALMAP`, `TC_MASKS`), `srgb`, `flip_green_channel` (normale DirectX : False), et `EditorAssetLibrary.save_loaded_asset`.

**Remplacer un asset partout :** `EditorAssetLibrary.consolidate_assets(nouveau, [ancien])` ; il laisse un redirecteur, à supprimer ensuite (`delete_directory` ou `delete_asset`).

**Lire le graphe d'un matériau :** `MaterialEditingLibrary.get_material_property_input_node(m, unreal.MaterialProperty.MP_ROUGHNESS)`, `get_material_property_input_node_output_name` (le canal : « G »), puis `get_inputs_for_material_expression(m, noeud)` en remontant.

**Analyser une HDRI du projet :** exporter la `TextureCube` par `AssetExportTask` vers un `.hdr` (latitude-longitude, RGBE), puis `tool/production/analyser_hdri.py` : place et hauteur du soleil, part de l'éclairement, luminance du ciel, intensité de l'*HDRI Backdrop* pour un éclairement voulu.

**Régler les propriétés d'un Blueprint par le MCP :** `ObjectTools.list_properties` avec `{"instance": {"refPath": ...}}` ; `ObjectTools.set_properties` avec `{"instance": ..., "values": "<JSON en chaîne>"}`. Le chemin d'un acteur change quand on le recrée : le relire avant chaque appel.

**L'*HDRI Backdrop* et Lumen (constaté sur UE 5.8) :**
- sa *Sky Light* est en *Captured Scene* : elle capture le dôme émissif, qui porte l'*Intensity* (en cd/m²) ; la *Sky Light* elle-même reste à 1 ;
- **le soleil de l'HDRI ne passe pas dans cette capture** : la scène ne reçoit que le ciel, sans ombre nette. Pour un vrai soleil, on ajoute une *Directional Light* calée sur celui de l'HDRI (azimut, hauteur, éclairement) ;
- ne pas passer la *Sky Light* en cubemap spécifiée : la scène devient noire ;
- après un changement, `SkyLightComponent.recapture_sky()` ;
- les propriétés réglées par `set_editor_property` s'appliquent au dôme sans qu'il faille relancer le script de construction.

**L'exposition physique (vérifié sur UE 5.8, avec le formateur) :**
- en *Metering Mode* *Manual*, *Apply Physical Camera Exposure* coché, l'EV100 de l'appareil vaut log2(N² × vitesse × 100 / ISO) : f/8, 1/250 s, ISO 100 donnent 14 ; f/4, 1/60 s donnent 9,9 ;
- l'*Exposure Compensation* s'ajoute en éclaircissant : +1 rend l'image un IL plus claire. Ce n'est pas un EV ;
- pour rester lisible, on porte l'exposition par les réglages de l'appareil (EV 11 à 15 en plein jour) et on laisse la compensation à 0 ;
- les sources doivent alors être en unités réelles : un ciel de jour en milliers de cd/m² (l'*Intensity* de l'*HDRI Backdrop*), le soleil en dizaines de milliers de lux. Une HDRI à l'intensité 1 avec une compensation de +12 donne une image juste, mais à l'échelle d'une scène de nuit : tout soleil, toute lampe en unités réelles l'éblouit ;
- **chez Epic :** le modèle *MFG Blank* éclaire sa scène par un *SunSky* à 75 000 lux, en exposition automatique physique (EV100 de −10 à 20) ; la documentation (*Using Physical Lighting Units*) donne les unités : lux pour la *Directional Light*, cd/m² pour la *Sky Light* et l'émissif (valeur du pixel × intensité), candelas par défaut pour les lampes ;
- **repères de photométrie** (hors documentation d'Epic) : soleil de 70 000 à 100 000 lux selon sa hauteur, ciel clair de 10 000 à 25 000 lux au sol, ciel de jour de quelques milliers de cd/m² ; règle du « f/16 au soleil » : EV 15 à ISO 100.

**Capturer l'interface (outillage `tool/production/slate.py`) :**
- **avant tout,** couper le ralentissement en arrière-plan, sans quoi la vue 3D n'est pas redessinée : `ConfigSettingsToolset.SetSectionProperties` sur `Editor / General / EditorPerformanceSettings` avec `{"bThrottleCPUWhenNotForeground": false}` ;
- capturer la fenêtre entière (`Screenshot` de `w1`) et découper d'après l'arbre `Snapshot` : positions en pixels physiques, tailles en pixels logiques ;
- un menu ouvert est une fenêtre à part : la capturer seule, puis la composer sous son bouton ;
- après un `load_level` par Python, remettre *Selection Mode* (`slate.activer_selection`).

**Attacher des acteurs en Python :** un acteur vide (`spawn_actor_from_class(unreal.Actor)`) a une racine mobile ; une forme statique ne s'y attache pas. Régler d'abord `racine.root_component.set_mobility(unreal.ComponentMobility.STATIC)`, puis `enfant.attach_to_actor(racine, '', KEEP_WORLD, KEEP_WORLD, KEEP_WORLD, False)`.

**Repérer le soleil d'une HDRI dans la scène :** capturer le ciel dans quatre directions (12 mm, pitch égal à la hauteur du soleil) et prendre le barycentre des pixels saturés. L'azimut tourne avec le lacet de l'acteur.

**Capturer avec une focale donnée :** `tool/production/capturer_camera.py <dossier> <nom> x y z roll pitch yaw focale` crée une *CineCamera* temporaire (capteur 36 × 20,25 mm), la pilote, capture, puis la supprime.

## 5. Ce qui ne marche pas, ou pas encore

- **`HighResShot`** (par `execute_console_command`) et **`AutomationLibrary.take_high_res_screenshot`**, lancés par le Python à distance : la commande est reçue, mais aucun fichier n'est écrit. Les captures du MCP les remplacent.
- **Le bac à sable `execute_tool_script`** du MCP n'importe pas `unreal` : il ne fait qu'enchaîner les outils du MCP.
- **Le mode « fichier » de l'exécution à distance** peut prendre un code littéral pour un chemin : `ue_python.py` passe donc toujours par un fichier temporaire.
- **`LevelEditorSubsystem.new_level`** échoue si le niveau existe déjà.
- **`AssetTools.fixup_referencers`** et **`Actor.rerun_construction_scripts`** ne sont pas exposés en Python.
- **Deux gestes font planter l'éditeur :**
  - dupliquer un niveau (`duplicate_asset`) puis l'ouvrir dans la même session ;
  - `SystemLibrary.execute_console_command(None, …)` : toujours passer le monde de l'éditeur.
- **Les niveaux résistent aux opérations d'assets :**
  - `delete_asset` laisse le `.umap` sur le disque : le supprimer éditeur fermé ;
  - `rename_asset` est annulé par la boîte « config INI… may need Find/Replace » : utiliser `EditorLoadingAndSavingUtils.save_map(monde, nouveau_chemin)` (*Save Current Level As*).

## 7. Emballer un projet pour les apprenants

1. Fermer proprement l'éditeur de production ; copier `Config`, `Content` et le `.uproject` dans un dossier d'emballage. Ne jamais épurer le projet de production.
2. Sur la copie : `activer_pilotage.py`, ouvrir, épurer par un script qui vérifie qu'il tourne bien sur la copie, contrôler les dépendances après réouverture.
3. `tool/production/emballer_projet.py <copie> <archive.zip>` : retire le pilotage, nettoie, refuse le contenu d'Epic ou de Fab, zippe.
4. Extraire l'archive dans un dossier neuf et l'ouvrir : niveau de démarrage, *Map Check*, journal.

## 6. Le poste

- Écran principal 1707 × 1067 en pixels logiques (mise à l'échelle Windows) ; second écran 1920 × 1080. Les coordonnées de Slate sont en pixels physiques.
- Python système 3.15, sans Pillow : il suffit aux deux clients. Pillow est dans `C:\Workspace\tools\py313-cad`.
