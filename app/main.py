
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.routeurs import ruches, sites, mesures, alertes

app = FastAPI(title="API Ruches")


app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)
app.include_router(alertes.routeur)


@app.exception_handler(HTTPException)
async def gerer_erreur(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict):
        return JSONResponse(
            status_code=exc.status_code,
            content=exc.detail
        )

    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


@app.get("/")
def accueil():
    return {"statut": "API Marche bien"}
