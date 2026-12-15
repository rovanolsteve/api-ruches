
from datetime import datetime
from fastapi.testclient import TestClient

from app.main import app
from app.donnees import ALERTES, MESURES
from app.modeles import Mesure

client = TestClient(app)


def creer_mesure(temperature):
    return Mesure(
        id_ruche="SN-CASA-014",
        horodatage=datetime.now(),
        poids_kg=30,
        temps_interne_c=temperature,
        humidite=60,
        batterie_pct=90
    )


def test_alerte_temperature_hausse():
    MESURES.clear()
    ALERTES.clear()

    premiere = creer_mesure(20)
    deuxieme = creer_mesure(32)

    MESURES.append(premiere)
    MESURES.append(deuxieme)

    from app.analyse import analyser_mesure
    analyser_mesure(deuxieme)

    assert len(ALERTES) == 1
    assert ALERTES[0].type == "temperature"
    assert "augmenté de 12.0" in ALERTES[0].message


def test_alerte_temperature_baisse():
    MESURES.clear()
    ALERTES.clear()

    premiere = creer_mesure(35)
    deuxieme = creer_mesure(23)

    MESURES.append(premiere)
    MESURES.append(deuxieme)

    from app.analyse import analyser_mesure
    analyser_mesure(deuxieme)

    assert len(ALERTES) == 1
    assert "baissé de 12.0" in ALERTES[0].message


def test_filtrer_alertes_temperature():
    ALERTES.clear()

    from app.modeles import Alerte

    ALERTES.append(Alerte(
        id_ruche="SN-CASA-014",
        type="temperature",
        message="Température élevée",
        creee_le=datetime.now()
    ))

    ALERTES.append(Alerte(
        id_ruche="SN-CASA-014",
        type="essaimage possible",
        message="Chute de poids",
        creee_le=datetime.now()
    ))

    reponse = client.get("/alertes?type=temperature")

    assert reponse.status_code == 200
    assert len(reponse.json()) == 1
    assert reponse.json()[0]["type"] == "temperature"


def test_site_introuvable():
    reponse = client.delete("/sites/XX-XXXX")

    assert reponse.status_code == 404
    assert reponse.json()["erreur"] == "site_introuvable"
