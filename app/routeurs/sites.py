
from fastapi import APIRouter, HTTPException
from app.donnees import SITES, trouver_site
from app.modeles import SiteReponse, SiteCreation
from app.erreurs import SiteIntrouvable
import asyncio
import time

routeur = APIRouter(prefix="/sites", tags=["Sites"])


# SITES
@routeur.get("")
def lister_sites(nom: str | None = None):
    if nom:
        resultat = []
        for site in SITES:
            if nom.lower() in site.nom.lower():
                resultat.append(site)
        return resultat
    return SITES


@routeur.post("", status_code=201, response_model=SiteReponse)
def creer_site(fiche: SiteCreation):
    if trouver_site(fiche.id) is not None:
        raise HTTPException(status_code=409, detail="Site déjà existant")

    SITES.append(fiche)
    return fiche


@routeur.delete("/{id_sites}", status_code=204)
def supprimer_sites(id_sites: str):
    try:
        site = trouver_site(id_sites)

        if site is None:
            raise SiteIntrouvable(id_sites)

    except SiteIntrouvable as erreur:
        raise HTTPException(
            status_code=404,
            detail={
                "erreur": "site_introuvable",
                "id_site": erreur.id_site
            }
        )

    SITES.remove(site)


# Passerelle
async def interroger_passerelle(id_site: str):
    await asyncio.sleep(1)
    return {"id_site": id_site, "etat": "en ligne"}


@routeur.get("/{id_site}/synchronisation")
async def synchroniser_sites(id_site: str):
    if trouver_site(id_site) is None:
        raise HTTPException(status_code=404, detail="Site Introuvable")

    return await interroger_passerelle(id_site)


@routeur.get("/synchronisation/sequentielle")
async def synchroniser_un_par_un():
    debut = time.perf_counter()
    resultats = []

    for site in SITES:
        resultat = await interroger_passerelle(site.id)
        resultats.append(resultat)

    fin = round(time.perf_counter() - debut, 1)
    return {"duree_s": fin, "sites": resultats}


@routeur.get("/synchronisation/parallele")
async def synchroniser_tous():
    debut = time.perf_counter()

    taches = [
        interroger_passerelle(site.id)
        for site in SITES
    ]

    resultats = await asyncio.gather(*taches)
    fin = round(time.perf_counter() - debut, 1)

    return {"duree_s": fin, "sites": resultats}
