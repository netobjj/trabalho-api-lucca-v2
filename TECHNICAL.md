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

## 🔧 Módulos e Funções

### 1. `fazer_requisicao(url: str, params: dict) -> dict`

**Responsabilidade:** Centralizar requisições HTTP com tratamento de erros

**Parâmetros:**
- `url`: URL do endpoint
- `params`: Dicionário de parâmetros de query

**Retorna:** Dicionário JSON da resposta

**Exceções:**
- `HTTPException(504)`: Timeout (>5s)
- `HTTPException(503)`: Erro de conexão/rede

**Exemplo:**
```python
dados = fazer_requisicao(
    GEOCODING_URL, 
    {"name": "São Paulo", "language": "pt"}
)
```

---

### 2. `buscar_coordenadas(cidade: str) -> Optional[dict]`

**Responsabilidade:** Converter nome de cidade em coordenadas geográficas

**Parâmetros:**
- `cidade`: Nome da cidade (ex: "São Paulo")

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
- Rejeita string vazia
- Valida tipo string
- Valida que latitude/longitude não são None

**Exceções:**
- `HTTPException(400)`: Entrada inválida
- `HTTPException(404)`: Cidade não encontrada
- `HTTPException(422)`: Coordenadas inválidas
- `HTTPException(504)`: Timeout na geocoding API
- `HTTPException(503)`: Erro na geocoding API

---

### 3. `classificar_risco(temperatura: float, umidade: int, chuva: float, vento: float) -> str`

**Responsabilidade:** Classificar nível de alerta com base em condições

**Parâmetros:**
- `temperatura`: Em Celsius
- `umidade`: Percentual (0-100)
- `chuva`: Precipitação em mm
- `vento`: Velocidade em km/h

**Retorna:** Uma de:
- `"ALERTA DE TEMPESTADE"` (chuva > 20mm)
- `"ALERTA DE VENTO EXTREMO"` (vento > 60 km/h)
- `"ALERTA DE CALOR EXTREMO"` (temp > 38°C)
- `"ALERTA DE FRIO EXTREMO"` (temp < 0°C)
- `"ALERTA DE AR SECO"` (umidade < 20%)
- `"Sem risco"` (normal)

**Lógica:** Prioridade (if/elif) → primeiro match vence

---

### 4. `buscar_clima(cidade: str) -> dict`

**Responsabilidade:** Orquestrador principal - obtém clima completo de uma cidade

**Fluxo:**
1. Valida entrada com `buscar_coordenadas()`
2. Chama Forecast API com coordenadas
3. Extrai valores de temperatura, umidade, chuva, vento
4. Classifica risco
5. Retorna estrutura unificada

**Retorna:**
```python
{
    "cidade": str,
    "estado": str,
    "pais": str,
    "latitude": float,
    "longitude": float,
    "timezone": str,
    "temperatura_celsius": float,
    "umidade_porcentagem": int,
    "chuva_mm": float,
    "vento_kmh": float,
    "risco": str
}
```

**Exceções:** Propaga exceções de `buscar_coordenadas()` ou `fazer_requisicao()`

---

### 5. `salvar_csv(dados: dict) -> None`

**Responsabilidade:** Append eficiente em CSV

**Estratégia:**
- Abre arquivo em modo `"a"` (append)
- `f.tell() == 0` detecta se arquivo está vazio → escreve header

**Vantagens:**
- Não recarrega arquivo completo (O(1) ao invés de O(n))
- Não duplica dados na memória
- Seguro para múltiplas writes

**Exceções:**
- `HTTPException(500)`: Erro de I/O

**Exemplo:**
```python
salvar_csv({
    "cidade": "São Paulo",
    "temperatura_celsius": 28.5,
    ...
})
```

---

### 6. `ler_csv_seguro(limite: int = None, offset: int = 0) -> list`

**Responsabilidade:** Leitura segura com paginação

**Parâmetros:**
- `limite`: Máximo de registros (None = sem limite)
- `offset`: Deslocamento (índice inicial)

**Retorna:** Lista de dicionários

**Comportamento:**
- Se arquivo não existe → retorna `[]`
- Aplica slicing: `df.iloc[offset:offset+limite]`
- Converte para lista de dicts

**Exceções:**
- `HTTPException(500)`: Erro ao ler arquivo

---

## 📊 Fluxo de Dados

### Requisição: GET /clima/São Paulo

```
Input: "São Paulo"
  │
  ├─→ buscar_coordenadas("São Paulo")
  │   ├─→ fazer_requisicao(GEOCODING_URL, {...})
  │   │   └─→ requests.get(timeout=5)
  │   └─→ Output: {"nome": "São Paulo", "latitude": -23.55, ...}
  │
  ├─→ buscar_clima("São Paulo")
  │   ├─→ fazer_requisicao(FORECAST_URL, {"latitude": -23.55, ...})
  │   │   └─→ requests.get(timeout=5)
  │   ├─→ classificar_risco(28.5, 65, 0, 12.5)
  │   └─→ Output: {"cidade": "São Paulo", "risco": "Sem risco", ...}
  │
  ├─→ salvar_csv({...})
  │   └─→ open("clima.csv", "a") → DataFrame.to_csv()
  │
  └─→ Return: JSON com dados climáticos

Tempo total: ~2-4s (2x HTTP)
CSV: cresce 1 linha
```

## 🔐 Validações e Erros

### Input Validation

| Campo | Validação | Erro |
|-------|-----------|------|
| `cidade` | não vazio, string, len > 0 | 400 |
| `latitude`/`longitude` | não None | 422 |
| `limite` (query) | 1-1000 | Validação FastAPI |
| `offset` (query) | >= 0 | Validação FastAPI |

### Error Handling

```python
try:
    fazer_requisicao()
except requests.exceptions.Timeout:
    # 504 Gateway Timeout
except requests.exceptions.RequestException:
    # 503 Service Unavailable
except FileNotFoundError:
    # Retorna []
except IOError:
    # 500 Internal Server Error
```

## 🏗️ Constants & Configuration

Todas as "magic values" foram centralizadas:

```python
# URLs
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# Arquivos
CSV_FILE = "clima.csv"

# Timeouts
REQUEST_TIMEOUT = 5  # segundos

# Mensagens
DEFAULT_VALUE = "Não informado"
RISK_LEVELS = {...}
RISK_THRESHOLDS = {...}
```

**Para modificar:** Edite valores no topo de `main.py`

## 🧪 Testabilidade

### Mock de Requisições

```python
from unittest.mock import patch

def test_buscar_coordenadas():
    with patch('main.fazer_requisicao') as mock:
        mock.return_value = {"results": [{"latitude": -23, "longitude": -46}]}
        result = buscar_coordenadas("São Paulo")
        assert result["latitude"] == -23
```

### Fixture CSV

```python
@pytest.fixture
def temp_csv(tmp_path):
    csv_path = tmp_path / "clima.csv"
    csv_path.write_text("cidade,temperatura_celsius,...")
    monkeypatch.setattr("main.CSV_FILE", str(csv_path))
    yield csv_path
```

## 📈 Performance

| Operação | Tempo | Gargalo |
|----------|-------|---------|
| GET /clima/São Paulo | 2-4s | APIs externas |
| POST salvar_csv | <10ms | I/O disco |
| GET /historico (100 registros) | ~50ms | pandas |
| GET /historico (1000 registros) | ~500ms | pandas |

**Otimizações feitas:**
- Append eficiente (não relê arquivo)
- Paginação (limite 1000)
- Timeout em requisições (não trava)

## 🔄 Possíveis Melhorias Futuras

1. **Cache de coordenadas**: TTL cache para evitar geocoding repetido
2. **Async/await**: Paralelizar requisições HTTP com asyncio
3. **Database**: SQLite ao invés de CSV (melhor performance)
4. **Autenticação**: API key para controlar uso
5. **Rate limiting**: Throttle por IP
6. **Observabilidade**: Prometheus metrics
7. **Tests**: Cobertura >80% com pytest
8. **CI/CD**: GitHub Actions para lint + testes

## 📚 Referências

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Open-Meteo API](https://open-meteo.com/en/docs)
- [Requests Library](https://docs.python-requests.org/)
- [Pandas Docs](https://pandas.pydata.org/docs/)
