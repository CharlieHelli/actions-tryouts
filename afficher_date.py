# À placer à la racine du projet
"""Affiche le jour et l'heure auxquels le script est exécuté."""

from datetime import datetime
from zoneinfo import ZoneInfo  # pour choisir le fuseau horaire

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def main():
    # Sans fuseau précisé, on obtiendrait l'heure du runner, qui est en UTC.
    maintenant = datetime.now(ZoneInfo("Europe/Paris"))

    # weekday() renvoie un numéro : 0 = lundi, 6 = dimanche.
    jour = JOURS[maintenant.weekday()]

    # strftime() transforme la date en texte :
    # %d = jour, %m = mois, %Y = année, %H = heure, %M = minutes
    date = maintenant.strftime("%d/%m/%Y")
    heure = maintenant.strftime("%H:%M")

    print(f"Nous sommes le {jour} {date} et il est {heure}.")


if __name__ == "__main__":
    main()
