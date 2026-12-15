
from datetime import datetime
from app.erreurs import VariationTemperature
from app.donnees import ALERTES, mesure_precedente
from app.modeles import Alerte, Mesure

SEUIL_CHUTE_KG = 5
SEUIL_TEMPERATURE_C = 10


def analyser_mesure(mesure: Mesure):
    precedente = mesure_precedente(mesure)

    if precedente is None:
        return

    # Détection d'une chute de poids
    chute = precedente.poids_kg - mesure.poids_kg

    if chute > SEUIL_CHUTE_KG:
        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type="essaimage possible",
            message=f"Chute de poids de {chute:.1f} kg",
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        print(f"NOTIFICATION ALERTE {alerte.type} POUR LA RUCHE {alerte.id_ruche}")

    # Détection d'une variation de température
    variation = mesure.temps_interne_c - precedente.temps_interne_c

    try:
        if abs(variation) > SEUIL_TEMPERATURE_C:
            raise VariationTemperature(mesure.id_ruche, variation)

    except VariationTemperature as erreur:
        if erreur.variation > 0:
            message = f"La température a augmenté de {erreur.variation:.1f} °C"
        else:
            message = f"La température a baissé de {abs(erreur.variation):.1f} °C"

        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type="temperature",
            message=message,
            creee_le=datetime.now(),
        )

        ALERTES.append(alerte)
        print(f"ALERTE TEMPERATURE : {message}")
