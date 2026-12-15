
from fastapi import APIRouter, HTTPException, Depends
from app.modeles import RucheReponse, RucheCreation
from app.donnees import RUCHES, trouver_ruche
from app.dependances import verifier_admin, obtenir_ruche_ou_404

routeur = APIRouter(prefix="/ruches", tags=["Ruches"])


@routeur.get("")
def lister_ruches(id_site: str | None = None):
    resultat = []
    for ruche in RUCHES:
        if id_site is None or ruche.id_site == id_site:
            resultat.append(ruche)
    return resultat


@routeur.get("/statistiques")
def statistiques_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        return {"nombres_ruches": 0, "poids_kg": 0}

    total = sum(ruche.poids_kg for ruche in RUCHES)
    return {
        "nombres_ruches": nombre,
        "poids_kg": round(total / nombre, 1)
    }


@routeur.get("/{id_ruche}", response_model=RucheReponse)
def lister_ruche_par_id(
    ruche: RucheCreation = Depends(obtenir_ruche_ou_404)
):
    return ruche


@routeur.post("", status_code=201, response_model=RucheReponse)
def creer_ruche(fiche: RucheCreation):
    if trouver_ruche(fiche.id) is not None:
        raise HTTPException(status_code=409, detail="Ruche déjà existante")
    RUCHES.append(fiche)
    return fiche


@routeur.delete(
    "/{id_ruche}",
    status_code=204,
    dependencies=[Depends(verifier_admin)]
)
def supprimer_ruches(
    ruche: RucheCreation = Depends(obtenir_ruche_ou_404)
):
    RUCHES.remove(ruche)
