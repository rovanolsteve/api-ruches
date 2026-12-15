
from fastapi import HTTPException, Header
from app.modeles import RucheCreation, SiteCreation
from app.donnees import trouver_ruche, trouver_site


def obtenir_ruche_ou_404(id_ruche: str) -> RucheCreation:
    ruche = trouver_ruche(id_ruche)
    if ruche is None:
        raise HTTPException(
            status_code=404,
            detail={"erreur": "ruche_introuvable"}
        )
    return ruche


def obtenir_site_ou_404(id_site: str) -> SiteCreation:
    site = trouver_site(id_site)
    if site is None:
        raise HTTPException(
            status_code=404,
            detail={"erreur": "site_introuvable"}
        )
    return site


def verifier_admin(x_role: str = Header("")):
    if x_role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Accès réservé à l'administrateur"
        )
