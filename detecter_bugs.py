# À placer dans : scripts/detecter_bugs.py
"""Cherche des bugs dans le projet : analyse du code, puis tests."""

import os          # pour vérifier si un dossier existe
import subprocess  # pour lancer des commandes, comme dans un terminal
import sys         # pour signaler un succès ou un échec à GitHub


def tester_commande(commande):
    """Lance une commande et renvoie True si elle a réussi, False sinon."""
    resultat = subprocess.run(commande)

    # Une commande terminée renvoie un numéro, le « returncode » :
    # 0 = tout va bien, autre nombre = il y a un problème.
    return resultat.returncode == 0


def analyser_code():
    """Analyse le code avec Ruff, sans l'exécuter."""
    print("Étape 1 : analyse du code", flush=True)
    # flush=True permet de vider le tampon pour afficher les messages dans l'ordre

    # Revient à taper dans un terminal :  ruff check . --select E9,F,B
    #   .         -> analyse tout le projet (le dossier actuel)
    #   --select  -> choisit les types d'erreurs à chercher :
    #                  E9 = erreurs de syntaxe (ex. : une parenthèse oubliée)
    #                  F  = noms qui n'existent pas, imports inutiles...
    #                  B  = pièges classiques de Python
    return tester_commande(["ruff", "check", ".", "--select", "E9,F,B"])


def lancer_tests():
    """Lance les tests avec pytest, si le projet a un dossier « tests »."""
    print("Étape 2 : tests", flush=True)

    if not os.path.isdir("tests"):
        print("-> Pas de dossier « tests » : on passe cette étape.")
        return True  # pas de tests, donc pas d'échec

    # Revient à taper dans un terminal :  python -m pytest tests
    return tester_commande(["python", "-m", "pytest", "tests"])


def main():
    """Lance les deux étapes, puis donne le résultat à GitHub."""
    # Chaque variable vaut True (réussi) ou False (problème trouvé).
    resultat_analyse = analyser_code()
    resultat_lancement = lancer_tests()

    # sys.exit() termine le script en renvoyant un numéro à GitHub :
    # 0 = coche verte, 1 = croix rouge dans la pull request.
    if resultat_analyse and resultat_lancement:
        print("Résultat : aucun problème trouvé.")
        sys.exit(0)
    else:
        print("Résultat : des problèmes ont été trouvés.")
        sys.exit(1)


if __name__ == "__main__":
    main()
