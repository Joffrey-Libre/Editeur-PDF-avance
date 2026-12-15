# Sécurité / Security

Français d'abord, English below.

## Français

### Signaler une faille

Si vous trouvez un problème de sécurité, merci de ne pas le publier tout de suite : utilisez l'onglet **Security → Report a vulnerability** du dépôt GitHub (signalement privé). À défaut, ouvrez un ticket en écrivant seulement « problème de sécurité, merci de me contacter », sans les détails. Les corrections de sécurité passent avant le reste.

### Ce que fait le logiciel avec les droits administrateur

- **Seul l'assistant des composants et le bouton « Désinstaller… » demandent des droits administrateur**, et uniquement pour installer ou retirer des **paquets de votre distribution** (`apt`, `dnf`, `zypper`, `pacman`). L'éditeur lui-même n'en demande jamais.
- **Le mot de passe n'est jamais vu par l'éditeur** quand le système propose `pkexec` : l'autorisation est demandée par le système (polkit), dans sa propre fenêtre. Sinon, l'éditeur vous demande le mot de passe dans sa fenêtre : il reste en mémoire le temps de l'opération, n'est écrit ni dans un fichier ni dans un journal, et n'est jamais passé sur une ligne de commande.
- **Les paquets viennent uniquement des dépôts officiels de votre distribution.** La liste exacte est affichée avant toute installation ou tout retrait, avec une dernière confirmation.
- **Le registre de ce qui a été ajouté** est un simple fichier texte dans votre dossier personnel (`~/.local/share/editeur-pdf-avance/`) : la désinstallation ne retire que ces paquets, jamais ceux qui étaient déjà là, ni ceux dont d'autres logiciels dépendent (cups, sane).

### Ce que le logiciel envoie sur le réseau

- **Une seule vérification automatique, une fois par jour au plus** : l'éditeur lit la page des versions publiées du projet sur GitHub (`api.github.com`, en HTTPS) pour annoncer une nouvelle version. Il n'envoie ni statistique, ni identifiant, ni compte, seulement la requête habituelle (votre adresse IP, le nom du programme). Elle se désactive en décochant « Vérifier une fois par jour » dans « À propos » (F1).
- **Le téléchargement d'une mise à jour n'a lieu que si vous cliquez** sur « Télécharger ». Il n'accepte que les adresses de GitHub (HTTPS, redirections comprises) et que les fichiers de ce dépôt ; il refuse toute version publiée sans fichier `.sha256`, supprime le fichier si l'empreinte ne correspond pas ou s'il n'est pas une AppImage, et ne remplace jamais l'ancien fichier de lui-même.
- **Le rapport de problème** n'est envoyé que si vous cliquez vous-même : le contenu est visible avant l'envoi, et les chemins, noms de fichiers, adresses et noms de machine sont masqués.

### Intégrité des versions

Chaque version est publiée avec un fichier `.sha256` (empreinte SHA-256 de l'AppImage). Vérifiez-la avant de lancer le fichier : `sha256sum -c Editeur-PDF-avance-X.Y.Z-x86_64.AppImage.sha256`. L'empreinte protège d'un fichier abîmé ou remplacé en route ; elle ne remplace pas une signature (non encore en place).

### Vérifications

Le dépôt contient une suite de tests automatiques (`tests/auto`) lancée avant chaque version. Le code est sous licence GPL-3.0 : vous êtes invité à le lire. Les composants embarqués et leurs licences sont listés dans `LICENCES-ET-SOURCES.md`.

## English

### Reporting a vulnerability

If you find a security problem, please do not publish it right away: use the repository's **Security → Report a vulnerability** tab (private report). Otherwise, open an issue saying only "security problem, please contact me", without details. Security fixes come before everything else.

### What the software does with administrator rights

- **Only the components assistant and the "Uninstall…" button ask for administrator rights**, and only to install or remove **your distribution's packages** (`apt`, `dnf`, `zypper`, `pacman`). The editor itself never asks for them.
- **The editor never sees the password** when the system offers `pkexec`: the authorization is requested by the system (polkit), in its own window. Otherwise, the editor asks for the password in its own window: it stays in memory for the duration of the operation, is never written to a file or a log, and is never passed on a command line.
- **Packages come only from your distribution's official repositories.** The exact list is shown before any installation or removal, with a final confirmation.
- **The record of what was added** is a plain text file in your home folder (`~/.local/share/editeur-pdf-avance/`): uninstalling removes only those packages, never those that were already there, nor those other software depends on (cups, sane).

### What the software sends over the network

- **One automatic check, at most once a day**: the editor reads the project's published releases page on GitHub (`api.github.com`, over HTTPS) to announce a new version. It sends no statistics, identifier or account, only the usual request (your IP address, the program name). It can be turned off by unticking “Check once a day” in “About” (F1).
- **An update is downloaded only if you click** “Download”. It accepts only GitHub addresses (HTTPS, redirects included) and only files from this repository; it refuses any release published without a `.sha256` file, deletes the file if the checksum does not match or if it is not an AppImage, and never replaces the old file by itself.
- **The problem report** is sent only if you click yourself: the content is visible before sending, and paths, file names, addresses and machine names are masked.

### Release integrity

Each release is published with a `.sha256` file (SHA-256 checksum of the AppImage). Check it before running the file: `sha256sum -c Editeur-PDF-avance-X.Y.Z-x86_64.AppImage.sha256`. The checksum protects against a damaged or swapped file; it does not replace a signature (not yet in place).

### Checks

The repository contains an automated test suite (`tests/auto`) run before each release. The code is under the GPL-3.0 license: you are invited to read it. The bundled components and their licenses are listed in `LICENCES-ET-SOURCES.md`.
