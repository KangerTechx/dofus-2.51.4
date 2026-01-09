"""
test.py
========
Script de test autonome pour valider le système :

- Téléchargement GitHub (petit ZIP)
- Téléchargement Google Drive (petit ZIP)
- Extraction dans /client
- Nettoyage automatique des ZIP
- Déplacement d'un fichier simple (.conf)
"""

import os
from downloads import download_github_release_files
from decompile import extract_zips, move_files

# =========================
# GITHUB
# =========================
# Repo public de ZIP
GITHUB_OWNER = "KangerTechx"
GITHUB_REPO = "wow-5.4.8"
GITHUB_RELEASE_TAG = ""

GITHUB_FILES = [
    "dofus-2.51.4.zip",
    "gfx.zip",
    "config.xml"
]

# =========================
# EXTRACTION
# =========================
EXTRACT_STRUCTURE = {
    "dofus-2.51.4.zip": ".",
    "gfx.zip": "dofus-2.51.4/content"
}

# =========================
# DEPLACEMENT FICHIER SIMPLE
# =========================
MOVE_FILES = {
    "config.xml": "dofus-2.51.4"
}


def main():
    os.makedirs("client", exist_ok=True)

    print("🧪 TEST - Téléchargement GitHub")
    download_github_release_files(
        owner=GITHUB_OWNER,
        repo=GITHUB_REPO,
        release_tag=GITHUB_RELEASE_TAG,
        files_list=GITHUB_FILES
    )

    print("\n🧪 TEST - Extraction")
    extract_zips(EXTRACT_STRUCTURE, cleanup=True)

    print("\n🧪 TEST - Déplacement fichier simple")
    move_files(MOVE_FILES)

    print("\n✅ TEST TERMINÉ")
    print("Vérifiez le dossier ./client :")


if __name__ == "__main__":
    main()
