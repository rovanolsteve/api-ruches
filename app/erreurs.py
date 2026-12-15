
class VariationTemperature(Exception):
    def __init__(self, id_ruche: str, variation: float):
        self.id_ruche = id_ruche
        self.variation = variation


class SiteIntrouvable(Exception):
    def __init__(self, id_site: str):
        self.id_site = id_site

