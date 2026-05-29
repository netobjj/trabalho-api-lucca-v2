# Documentação Técnica - Sistema de Alerta Climático

## 📐 Arquitetura

### Camadas

```
┌─────────────────────────────────────┐
│     FastAPI Routes                  │
│  (route_home, clima, historico)     │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│   Business Logic Layer              │
│  (buscar_clima, classificar_risco)  │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│   Integration Layer                 │
│  (fazer_requisicao, salvar_csv,     │
│   ler_csv_seguro)                   │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│   External Services                 │
│  (Open-Meteo APIs, File System)     │
└─────────────────────────────────────┘
```

## 🔧 Funções Principais

### 1. `fazer_requisicao(url: str, params: dict) -> dict`

**Responsabilidade:** Centralizar requisições HTTP com tratamento de erros

- Timeout: 5 segundos
- Valida status code
- Retorna JSON da resposta

**Exceções:**
- `HTTPException(504)`: Timeout
- `HTTPException(503)`: Erro de conexão

---

### 2. `buscar_coordenadas(cidade: str) -> Optional[dict]`

**Responsabilidade:** Converter nome de cidade em coordenadas

**Retorna:**
```python
{
    "nome": str,
    "pais": str,
    "estado": str,
    "latitude": float,
    "longitude": float,
    "timezone": str
}
```

**Validações:**
- String não-vazia
- Latitude/longitude válidas

---

### 3. `classificar_risco(temperatura: float, umidade: int, chuva: float, vento: float) -> str`

**Responsabilidade:** Classificar nível de alerta

**Retorna:**
- `"ALERTA DE TEMPESTADE"` (chuva > 20mm)
- `"ALERTA DE VENTO EXTREMO"` (vento > 60 km/h)
- `"ALERTA DE CALOR EXTREMO"` (temp > 38°C)
- `"ALERTA DE FRIO EXTREMO"` (temp < 0°C)
- `"ALERTA DE AR SECO"` (umidade < 20%)
- `"Sem risco"` (normal)

---

### 4. `buscar_clima(cidade: str) -> dict`

**Responsabilidade:** Orquestrador - obtém clima completo

**Fluxo:**
1. Valida entrada com `buscar_coordenadas()`
2. Chama Forecast API
3. Extrai valores
4. Classifica risco
5. Retorna estrutura unificada

---

### 5. `salvar_csv(dados: dict) -> None`

**Responsabilidade:** Append eficiente em CSV

**Estratégia:**
- Abre arquivo em modo `"a"` (append)
- `f.tell() == 0` detecta se arquivo está vazio

---

### 6. `ler_csv_seguro(limite: int = None, offset: int = 0) -> list`

**Responsabilidade:** Leitura segura com paginação

- Retorna `[]` se arquivo não existe
- Aplica slicing para paginação

---

## 📊 Fluxo de Dados

### GET /clima/São Paulo

```
Input: "São Paulo"
  ↓
buscar_coordenadas() → fazer_requisicao(GEOCODING_URL)
  ↓
fazer_requisicao(FORECAST_URL)
  ↓
classificar_risco() → RISK_LEVELS
  ↓
salvar_csv()
  ↓
Return: JSON com dados climáticos
```

**Tempo total:** ~2-4s (2x HTTP)

---

## 🔐 Validações

| Campo | Validação | Erro |
|-------|-----------|------|
| `cidade` | não vazio, string | 400 |
| `latitude`/`longitude` | não None | 422 |
| `limite` | 1-1000 | Validação FastAPI |
| `offset` | >= 0 | Validação FastAPI |

---

## 🏗️ Constants

```python
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
CSV_FILE = "clima.csv"
REQUEST_TIMEOUT = 5

RISK_THRESHOLDS = {
    "precipitation": 20,
    "wind_speed": 60,
    "temperature_high": 38,
    "temperature_low": 0,
    "humidity_low": 20
}
```

---

## 📈 Performance

| Operação | Tempo |
|----------|-------|
| GET /clima/São Paulo | 2-4s |
| POST salvar_csv | <10ms |
| GET /historico (100) | ~50ms |
| GET /historico (1000) | ~500ms |

---

## 🔄 Possíveis Melhorias

1. Cache de coordenadas (TTL)
2. Async/await para requisições paralelas
3. Database (SQLite ao invés de CSV)
4. Autenticação com API key
5. Rate limiting
6. Observabilidade (Prometheus)
7. Testes (pytest >80% coverage)
8. CI/CD (GitHub Actions)
