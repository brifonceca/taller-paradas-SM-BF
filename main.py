from fastapi import FastAPI
from pydantic import BaseModel

class Paradas(BaseModel):
    altura: int
    latitud: float
    longitud:float
    avcorta:str
    calle:str

class Localizacion(BaseModel):
    latitud:float
    longitud:float

paradas = [
    Paradas(altura=2408, latitud=0.0, longitud=0.0, avcorta="Av. Inmigrantes", calle="Avenida de los Inmigrantes"),
    Paradas(altura=1522, latitud=0.0, longitud=0.0, avcorta="Av. Ramos Mejia", calle="Avenida Doctor José María Ramos Mejía"),
    Paradas(altura=1363, latitud=0.0, longitud=0.0, avcorta="Av. Ramos Mejia", calle="Avenida Doctor José María Ramos Mejía"),
    Paradas(altura=922, latitud=0.0, longitud=0.0, avcorta="Av. Alem", calle="Avenida Leandro N. Alem"),
    Paradas(altura=651, latitud=0.0, longitud=0.0, avcorta="Av. Cordoba", calle="Avenida Córdoba"),
    Paradas(altura=953, latitud=0.0, longitud=0.0, avcorta="Av. Cordoba", calle="Avenida Córdoba"),
    Paradas(altura=1151, latitud=0.0, longitud=0.0, avcorta="Av. Cordoba", calle="Avenida Córdoba"),
    Paradas(altura=620, latitud=0.0, longitud=0.0, avcorta="Talcahuano", calle="Talcahuano"),
    Paradas(altura=1437, latitud=0.0, longitud=0.0, avcorta="Lavalle", calle="Lavalle"),
    Paradas(altura=1717, latitud=0.0, longitud=0.0, avcorta="Lavalle", calle="Lavalle"),
    Paradas(altura=2059, latitud=0.0, longitud=0.0, avcorta="Lavalle", calle="Lavalle"),
    Paradas(altura=2269, latitud=0.0, longitud=0.0, avcorta="Lavalle", calle="Lavalle"),
    Paradas(altura=2491, latitud=0.0, longitud=0.0, avcorta="Lavalle", calle="Lavalle"),
    Paradas(altura=442, latitud=0.0, longitud=0.0, avcorta="Av. Pueyrredon", calle="Avenida Pueyrredón"),
    Paradas(altura=274, latitud=0.0, longitud=0.0, avcorta="Av. Pueyrredon", calle="Avenida Pueyrredón"),
    Paradas(altura=121, latitud=0.0, longitud=0.0, avcorta="Av. Jujuy", calle="Avenida Jujuy"),
    Paradas(altura=2831, latitud=0.0, longitud=0.0, avcorta="Moreno", calle="Moreno"),
    Paradas(altura=3097, latitud=0.0, longitud=0.0, avcorta="Moreno", calle="Moreno"),
    Paradas(altura=3279, latitud=0.0, longitud=0.0, avcorta="Moreno", calle="Moreno"),
    Paradas(altura=3481, latitud=0.0, longitud=0.0, avcorta="Moreno", calle="Moreno"),
    Paradas(altura=333, latitud=0.0, longitud=0.0, avcorta="Av. Boedo", calle="Avenida Boedo"),
    Paradas(altura=671, latitud=0.0, longitud=0.0, avcorta="Av. Boedo", calle="Avenida Boedo"),
    Paradas(altura=977, latitud=0.0, longitud=0.0, avcorta="Av. Boedo", calle="Avenida Boedo"),
    Paradas(altura=1453, latitud=0.0, longitud=0.0, avcorta="Av. Boedo", calle="Avenida Boedo"),
    Paradas(altura=1863, latitud=0.0, longitud=0.0, avcorta="Av. Boedo", calle="Avenida Boedo"),
    Paradas(altura=2085, latitud=0.0, longitud=0.0, avcorta="Av. Boedo", calle="Avenida Boedo"),
    Paradas(altura=187, latitud=0.0, longitud=0.0, avcorta="Av. Saenz", calle="Avenida Sáenz"),
    Paradas(altura=429, latitud=0.0, longitud=0.0, avcorta="Av. Saenz", calle="Avenida Sáenz"),
    Paradas(altura=661, latitud=0.0, longitud=0.0, avcorta="Av. Saenz", calle="Avenida Sáenz"),
    Paradas(altura=839, latitud=0.0, longitud=0.0, avcorta="Av. Saenz", calle="Avenida Sáenz"),
    Paradas(altura=1373, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=1827, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=2099, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=2283, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=2729, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=2975, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=3387, latitud=0.0, longitud=0.0, avcorta="Av. Rabanal", calle="Avenida Intendente Francisco Rabanal"),
    Paradas(altura=3681, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
    Paradas(altura=3951, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
    Paradas(altura=4351, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
    Paradas(altura=4667, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
    Paradas(altura=5291, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
    Paradas(altura=5817, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
    Paradas(altura=6045, latitud=0.0, longitud=0.0, avcorta="Av. Roca", calle="Avenida Coronel Roca"),
]

app = FastAPI()


@app.post("/api/localización")
async def create_localizacion(localizacion:Localizacion):
    print(localizacion) 