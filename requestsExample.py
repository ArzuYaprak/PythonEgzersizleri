import requests

class sucRaporu():
    def __init__(self, bolge, tarih, suc_tipi="all-crime"):
        self.bolge = bolge
        self.tarih = tarih
        self.suc_tipi = suc_tipi
        self.suclar = self.suclari_bul()

    def suclari_bul(self):
        suc_URL = "https://data.police.uk/api/crimes-no-location"
        
        payload = {
            "category":self.suc_tipi,
            "force":self.bolge,
            "date":self.tarih
        }
        response = requests.get(suc_URL,params = payload)
        
        if response.status_code == 200:
            return response.json()
        else:
            return None
        
sr = sucRaporu("city-of-london","2020-01")
print(sr.suclar) 