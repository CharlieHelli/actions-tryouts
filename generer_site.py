# À placer à la racine du projet
"""Crée une petite page web dans le dossier « site »."""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

# Le contenu de la page. {date} sera remplacé par la vraie date.
PAGE = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Mon site</title>
</head>
<body>
  <h1>Bonjour !</h1>
  <p>Ce site a été mis en ligne automatiquement le {date}.</p>
</body>
</html>
"""


def main():
    maintenant = datetime.now(ZoneInfo("Europe/Paris"))
    date = maintenant.strftime("%d/%m/%Y à %H:%M")

    # Crée le dossier « site » (sans erreur s'il existe déjà).
    dossier = Path("site")
    dossier.mkdir(exist_ok=True)

    # Écrit la page dans site/index.html.
    fichier = dossier / "index.html"
    fichier.write_text(PAGE.format(date=date), encoding="utf-8")
    print(f"Page créée : {fichier}")


if __name__ == "__main__":
    main()
