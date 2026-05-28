import logging
from typing import Optional
from concurrent.futures import ThreadPoolExecutor

import requests
import pandas as pd
from fastapi import FastAPI, HTTPException, Query

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Constants
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
CSV_FILE = "clima.csv"
REQUEST_TIMEOUT = 5
DEFAULT_VALUE = "Não informado"

RISK_THRESHOLDS = {
    "precipitation": 20,
    "wind_speed": 60,
    "temperature_high": 38,
    "temperature_low": 0,
    "humidity_low": 20
}

RISK_LEVELS = {
    "storm": "ALERTA DE TEMPESTADE",
    "extreme_wind": "ALERTA DE VENTO EXTREMO",
    "extreme_heat": "ALERTA DE CALOR EXTREMO",
    "extreme_cold": "ALERTA DE FRIO EXTREMO",
    "dry_air": "ALERTA DE AR SECO",
    "safe": "Sem risco"
}

app = FastAPI(
    title="Sistema de Alerta Climático Mundial",
    description="API que busca qualquer cidade do mundo e consulta o clima atual usando Open-Meteo",
    version="2.0"
)


def fazer_requisicao(url: str, params: dict) -> dict:
    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        logger.error(f"Timeout na requisição para {url}")
        raise HTTPException(status_code=504, detail="Serviço indisponível (timeout)")
    except requests.exceptions.RequestException as e:
        logger.error(f"Erro na requisição para {url}: {str(e)}")
        raise HTTPException(status_code=503, detail="Erro ao consultar serviço externo")


def buscar_coordenadas(cidade: str) -> Optional[dict]:
    if not cidade or not isinstance(cidade, str) or len(cidade.strip()) == 0:
        logger.warning(f"Entrada inválida de cidade: {repr(cidade)}")
        raise HTTPException(status_code=400, detail="Cidade deve ser uma string não-vazia")

    logger.info(f"Buscando coordenadas para: {cidade}")
    parametros = {
        "name": cidade,
        "count": 1,
        "language": "pt",
        "format": "json"
    }

    try:
        dados = fazer_requisicao(GEOCODING_URL, parametros)
    except HTTPException:
        raise

    if "results" not in dados or not dados["results"]:
        logger.warning(f"Cidade não encontrada: {cidade}")
        raise HTTPException(status_code=404, detail=f"Cidade '{cidade}' não encontrada")

    resultado = dados["results"][0]

    lat = resultado.get("latitude")
    lon = resultado.get("longitude")

    if lat is None or lon is None:
        logger.error(f"Coordenadas inválidas para {cidade}: lat={lat}, lon={lon}")
        raise HTTPException(status_code=422, detail="Coordenadas inválidas da API")

    coordenadas = {
        "nome": resultado.get("name", cidade),
        "pais": resultado.get("country", DEFAULT_VALUE),
        "estado": resultado.get("admin1", DEFAULT_VALUE),
        "latitude": lat,
        "longitude": lon,
        "timezone": resultado.get("timezone", DEFAULT_VALUE)
    }

    logger.info(f"Coordenadas encontradas: {coordenadas['nome']}")
    return coordenadas


def classificar_risco(temperatura: float, umidade: int, chuva: float, vento: float) -> str:
    if chuva > RISK_THRESHOLDS["precipitation"]:
        return RISK_LEVELS["storm"]
    elif vento > RISK_THRESHOLDS["wind_speed"]:
        return RISK_LEVELS["extreme_wind"]
    elif temperatura > RISK_THRESHOLDS["temperature_high"]:
        return RISK_LEVELS["extreme_heat"]
    elif temperatura < RISK_THRESHOLDS["temperature_low"]:
        return RISK_LEVELS["extreme_cold"]
    elif umidade < RISK_THRESHOLDS["humidity_low"]:
        return RISK_LEVELS["dry_air"]

    return RISK_LEVELS["safe"]


def buscar_clima(cidade: str) -> dict:
    coordenadas = buscar_coordenadas(cidade)

    logger.info(f"Buscando clima para {coordenadas['nome']}")
    parametros = {
        "latitude": coordenadas["latitude"],
        "longitude": coordenadas["longitude"],
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": coordenadas["timezone"]
    }

    try:
        dados_api = fazer_requisicao(FORECAST_URL, parametros)
    except HTTPException:
        raise

    if "current" not in dados_api:
        logger.error(f"Resposta inválida da API para {coordenadas['nome']}")
        raise HTTPException(status_code=422, detail="Dados climáticos indisponíveis")

    atual = dados_api["current"]

    temperatura = round(atual.get("temperature_2m", 0), 1)
    umidade = atual.get("relative_humidity_2m", 0)
    chuva = atual.get("precipitation", 0)
    vento = round(atual.get("wind_speed_10m", 0), 1)

    risco = classificar_risco(temperatura, umidade, chuva, vento)

    dados_tratados = {
        "cidade": coordenadas["nome"],
        "estado": coordenadas["estado"],
        "pais": coordenadas["pais"],
        "latitude": coordenadas["latitude"],
        "longitude": coordenadas["longitude"],
        "timezone": coordenadas["timezone"],
        "temperatura_celsius": temperatura,
        "umidade_porcentagem": umidade,
        "chuva_mm": chuva,
        "vento_kmh": vento,
        "risco": risco
    }

    logger.info(f"Clima obtido para {coordenadas['nome']}: {risco}")
    return dados_tratados


def salvar_csv(dados: dict) -> None:
    try:
        with open(CSV_FILE, "a") as f:
            df = pd.DataFrame([dados])
            df.to_csv(f, header=f.tell() == 0, index=False)
        logger.info(f"Dados salvos em {CSV_FILE}")
    except IOError as e:
        logger.error(f"Erro ao salvar CSV: {str(e)}")
        raise HTTPException(status_code=500, detail="Erro ao salvar dados")


def ler_csv_seguro(limite: int = None, offset: int = 0) -> list:
    try:
        df = pd.read_csv(CSV_FILE)
        if limite:
            df = df.iloc[offset:offset + limite]
        return df.to_dict(orient="records")
    except FileNotFoundError:
        logger.warning(f"Arquivo {CSV_FILE} não encontrado")
        return []
    except Exception as e:
        logger.error(f"Erro ao ler CSV: {str(e)}")
        raise HTTPException(status_code=500, detail="Erro ao ler histórico")



@app.get("/")
def route_home():
    return {"mensagem": "Sistema de Alerta Climático Mundial funcionando"}


@app.get("/clima/{cidade}")
def clima(cidade: str):
    logger.info(f"GET /clima/{cidade}")
    dados = buscar_clima(cidade)
    salvar_csv(dados)
    return dados


@app.get("/historico")
def historico(limite: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0)):
    logger.info(f"GET /historico?limite={limite}&offset={offset}")
    dados = ler_csv_seguro(limite, offset)
    return {"total": len(dados), "dados": dados}
