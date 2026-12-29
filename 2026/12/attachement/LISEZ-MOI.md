# Vidéo longue d'Étienne : attachement (à mettre en ligne sur YouTube)

Vidéo déjà montée (27 min 54 s, 1920×1080, sans sous-titres). GitHub refuse les fichiers de plus de 100 Mo : elle est découpée en 8 morceaux à recoller.

## 1. Recoller la vidéo
Télécharger les 8 fichiers `attachement-montage.mp4.part00` à `part07` dans un même dossier, puis :
- **Mac / Linux** : `cat attachement-montage.mp4.part* > attachement-montage.mp4`
- **Windows (invite de commandes)** : `copy /b attachement-montage.mp4.part00+attachement-montage.mp4.part01+attachement-montage.mp4.part02+attachement-montage.mp4.part03+attachement-montage.mp4.part04+attachement-montage.mp4.part05+attachement-montage.mp4.part06+attachement-montage.mp4.part07 attachement-montage.mp4`

Contrôle : le fichier fait 701 925 198 octets, SHA-256 `cf36fc5bfb2e6dabdf2fefd7dd6f409f37f19fd01f65002785cd1fd33b225b2f`.

## 2. Mettre en ligne (YouTube Studio, chaîne Uniliance)
1. Créer › Importer des vidéos › `attachement-montage.mp4`.
2. **Titre** : `Dépendance affective : mon histoire d'attachement et une pratique en 3 étapes`
3. **Description** : copier tout le contenu de `description-youtube.txt` (les chapitres « 0:00 … » doivent rester en début de ligne).
4. **Miniature** : `miniature-attachement.jpg`.
5. « Non, cette vidéo n'est pas conçue pour les enfants », catégorie Personnes et blogs. Tags : attachement, dépendance affective, théorie de l'attachement, ennéagramme, spiritualité incarnée, développement personnel, coaching existentiel, Château Intérieur.
6. Visibilité : Public, ou programmée à la date voulue par Étienne.

## 3. Après
Quand YouTube a fini de traiter la vidéo, supprimer le dossier `2026/12/attachement/` de la branche `videos` (il pèse 700 Mo). Pour des reels tirés de cette vidéo, demander à Claude : la transcription mot à mot existe.
