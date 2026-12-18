# French For Real — pipeline quotidien

Compte Instagram : **@frenchforreal.daily** (anglais, apprenants du français).
Publication : **Buffer** (plan gratuit, max 10 posts programmés à la fois).
- Identifiants Buffer, adresse du récap et lien du tableau de suivi : fournis dans la consigne de la tâche planifiée (pas dans ce dépôt public).
- Vérifier avant toute action que le canal Buffer s'appelle bien frenchforreal.daily ; sinon ne rien publier.

## Calendrier
- Jour N du plan = publié le **2026-12-17 + N jours** à **18:00 Europe/Paris** (jour 1 = 18/12/2026, jour 2 = 19/12, …).
- Chaque matin (~6h Paris), la tâche prépare le post de **demain** (J+1) et envoie le récap du jour.
- Avant de créer un post, vérifier dans Buffer (list_posts, status scheduled/sent, dueAt) qu'aucun post n'est déjà programmé ce jour-là. Si oui : ne rien recréer.

## Fabriquer un post
1. Lire l'entrée du jour N dans `plan/plan_100_jours.json` (ligne N : jour, catégorie, expression, version manuel, sens EN, prononciation, exemple FR, exemple EN, fréquence, accroche, nuance).
2. Écrire `specs/NNN.json` sur le modèle de `specs/002.json` (6 slides : cover / textbook / real / example / bonus / cta). Types de slide disponibles : voir `engine/render.py` (LAYOUT).
   - Contenu en anglais, exemples en français authentique. **Pas de caricature** : uniquement des usages réellement courants ; signaler les nuances (registre, âge).
   - Pas d'emoji dans les champs texte simples (le rendu ne les affiche pas) ; utiliser `emoji`, `sms_emoji`, `q_emoji`.
   - Pour les posts « À ne pas dire », la slide textbook montre la mauvaise formule barrée, la slide real la bonne.
3. Rendre : `python3 engine/render.py specs/NNN.json posts/NNN` puis **regarder l'aperçu** `posts/NNN_apercu.png` (texte qui déborde, chevauchements) et corriger si besoin.
4. Commit + push sur `main` (images dans `posts/NNN/01.png` … `06.png`).
5. Buffer : `upload_asset` avec l'URL `https://raw.githubusercontent.com/FrenchForReal/frenchforreal-posts/main/posts/NNN/0X.png` pour chaque slide (alt text = texte principal de la slide), puis `create_post` : channelId du canal frenchforreal.daily, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = J+1 18:00:00+01:00 (+02:00 en heure d'été), `metadata.instagram = {type: "post", shouldShareToFeed: true}`, assets dans l'ordre.
   (Si l'upload par URL échoue : upload par fichier, PUT vers uploads.buffer.com.)
6. Légende (anglais, ≤ 2200 caractères) : accroche + emoji, explication en 2-3 lignes avec flèches →, 1-2 exemples, phrase d'appel (save / comment), question, puis hashtags :
   `#learnfrench #frenchlanguage #frenchslang #speakfrench #frenchvocabulary #realfrench` (+1 ou 2 spécifiques au sujet).
7. Mettre à jour le statut dans le tableau de suivi du plan (colonne Statut : « Prêt » une fois programmé, « Publié » une fois publié) si le connecteur Claude Docs est disponible ; sinon ignorer.

## Récap quotidien (email)
- Envoyé via le connecteur Gmail, à l'adresse indiquée dans la consigne de la tâche.
- Objet : `French For Real — récap du JJ/MM`
- En français, court, en HTML simple. Contenu :
  - Post d'hier (jour N-1) : statut, likes, commentaires, portée/impressions, enregistrements, partages (Buffer list_posts includeMetrics / get_aggregated_post_metrics).
  - Totaux des 7 derniers jours (get_aggregated_post_metrics).
  - Abonnés et messages privés : seulement si une source les fournit ; sinon le dire en une ligne (Buffer gratuit ne les donne pas).
  - Aperçu du post de demain (expression + accroche) + rappel : « réponds à ce mail ou écris à Claude avant 18h pour l'annuler ».
  - Toute erreur (post en échec dans Buffer, file pleine, connecteur absent).
