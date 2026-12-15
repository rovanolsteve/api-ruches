
from app.modeles import RucheCreation, SiteCreation, Mesure, Alerte


def sites_de_depart() -> list[SiteCreation]:
    return [
        SiteCreation(id="SN-CASA", nom="Ziguinchor", pays="Sénégal", climat="soudano-sahélien"),
        SiteCreation(id="SN-BIGN", nom="Bignona", pays="Sénégal", climat="soudano-sahélien"),
        SiteCreation(id="SN-KOLD", nom="Kolda", pays="Sénégal", climat="soudano-sahélien"),
        SiteCreation(id="CI-MAN", nom="Man", pays="Côte d'Ivoire", climat="tropical humide")
    ]


def ruches_de_depart() -> list[RucheCreation]:
    ruches = []
    donnees = [
        ("SN-CASA-014", "SN-CASA", "Coop. Kassoumay", 12.5833, -16.2833, 34.2),
        ("SN-CASA-015", "SN-CASA", "Coop. Kassoumay", 12.5841, -16.2827, 29.8),
        ("SN-CASA-016", "SN-CASA", "Coop. Kassoumay", 12.5850, -16.2819, 32.5),
        ("SN-CASA-017", "SN-CASA", "Coop. Kassoumay", 12.5827, -16.2840, 27.9),
        ("SN-CASA-018", "SN-CASA", "Coop. Kassoumay", 12.5860, -16.2820, 36.1),
        ("SN-BIGN-001", "SN-BIGN", "Coop. Fogny", 12.8100, -16.2300, 31.5),
        ("SN-BIGN-002", "SN-BIGN", "Coop. Fogny", 12.8110, -16.2290, 28.7),
        ("SN-BIGN-003", "SN-BIGN", "Coop. Fogny", 12.8090, -16.2310, 35.4),
        ("SN-BIGN-004", "SN-BIGN", "Coop. Fogny", 12.8120, -16.2320, 26.8),
        ("SN-BIGN-005", "SN-BIGN", "Coop. Fogny", 12.8080, -16.2280, 33.6),
        ("SN-KOLD-001", "SN-KOLD", "Coop. Fouladou", 12.8900, -14.9400, 30.4),
        ("SN-KOLD-002", "SN-KOLD", "Coop. Fouladou", 12.8910, -14.9390, 37.2),
        ("SN-KOLD-003", "SN-KOLD", "Coop. Fouladou", 12.8890, -14.9410, 33.1),
        ("SN-KOLD-004", "SN-KOLD", "Coop. Fouladou", 12.8920, -14.9420, 25.9),
        ("SN-KOLD-005", "SN-KOLD", "Coop. Fouladou", 12.8880, -14.9380, 35.8),
        ("CI-MAN-001", "CI-MAN", "Coop. Tonkpi", 7.4100, -7.5500, 38.6),
        ("CI-MAN-002", "CI-MAN", "Coop. Tonkpi", 7.4110, -7.5490, 42.3),
        ("CI-MAN-003", "CI-MAN", "Coop. Tonkpi", 7.4090, -7.5510, 34.7),
        ("CI-MAN-004", "CI-MAN", "Coop. Tonkpi", 7.4120, -7.5520, 29.5),
        ("CI-MAN-005", "CI-MAN", "Coop. Tonkpi", 7.4080, -7.5480, 40.1),
    ]

    for identifiant, site, coop, lat, lon, poids in donnees:
        ruches.append(RucheCreation(
            id=identifiant,
            id_site=site,
            cooperative=coop,
            latitude_ref=lat,
            longitude_ref=lon,
            statut="active",
            poids_kg=poids
        ))

    return ruches


SITES = sites_de_depart()
RUCHES = ruches_de_depart()
MESURES: list[Mesure] = []
ALERTES: list[Alerte] = []


def trouver_ruche(id_ruche: str):
    for ruche in RUCHES:
        if ruche.id == id_ruche:
            return ruche
    return None


def trouver_site(id_site: str):
    for site in SITES:
        if site.id == id_site:
            return site
    return None


def mesure_precedente(mesure: Mesure):
    mesures_de_la_ruche = [
        m for m in MESURES if m.id_ruche == mesure.id_ruche
    ]
    if len(mesures_de_la_ruche) < 2:
        return None
    return mesures_de_la_ruche[-2]
