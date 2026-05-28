# Sistema de Alerta Climático Mundial

API FastAPI que consulta dados climáticos de qualquer cidade do mundo usando Open-Meteo e classifica riscos meteorológicos automaticamente.

## 🌍 Características

- ✅ Busca de clima em tempo real para qualquer cidade
- 🚨 Classificação automática de alertas (tempestade, vento extremo, calor/frio extremo, ar seco)
- 📊 Histórico paginado de consultas
- ⚡ Requisições com timeout (5s)
- 📝 Logging estruturado
- 🔐 Validação robusta de entrada
- 🛡️ Tratamento de erros específicos com HTTP status codes

## 🚀 Quickstart

### Instalação

```bash
# Clonar repositório
git clone <seu-repositorio>
cd projeto

# Criar ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### Executar

```bash
# Iniciar servidor
uvicorn main:app --reload

# API disponível em http://localhost:8000
# Documentação interativa: http://localhost:8000/docs
```

## 📚 Endpoints

### 1. Status da API
```bash
GET /
```
**Resposta:**
```json
{
  "mensagem": "Sistema de Alerta Climático Mundial funcionando"
}
```

---

### 2. Buscar Clima de uma Cidade
```bash
GET /clima/{cidade}
```

**Parâmetros:**
- `cidade` (string, obrigatório): Nome da cidade em português

**Exemplo:**
```bash
curl http://localhost:8000/clima/São%20Paulo
```

**Resposta (200):**
```json
{
  "cidade": "São Paulo",
  "pais": "Brazil",
  "estado": "São Paulo",
  "latitude": -23.5505,
  "longitude": -46.6333,
  "timezone": "America/Sao_Paulo",
  "temperatura_celsius": 28.5,
  "umidade_porcentagem": 65,
  "chuva_mm": 0.0,
  "vento_kmh": 12.5,
  "risco": "Sem risco"
}
```

**Erros:**
- `400`: Cidade vazia ou inválida
- `404`: Cidade não encontrada
- `504`: Serviço indisponível (timeout)
- `503`: Erro ao consultar serviço externo

---

### 3. Histórico de Consultas
```bash
GET /historico?limite=100&offset=0
```

**Parâmetros:**
- `limite` (int, opcional): Quantidade de registros (padrão: 100, máximo: 1000)
- `offset` (int, opcional): Deslocamento (padrão: 0)

**Exemplo:**
```bash
curl "http://localhost:8000/historico?limite=10&offset=0"
```

**Resposta (200):**
```json
{
  "total": 2,
  "dados": [
    {
      "cidade": "São Paulo",
      "pais": "Brazil",
      "estado": "São Paulo",
      "latitude": -23.5505,
      "longitude": -46.6333,
      "timezone": "America/Sao_Paulo",
      "temperatura_celsius": 28.5,
      "umidade_porcentagem": 65,
      "chuva_mm": 0.0,
      "vento_kmh": 12.5,
      "risco": "Sem risco"
    }
  ]
}
```

## 🎯 Classificação de Risco

Os alertas são classificados pela seguinte prioridade:

| Condição | Threshold | Alerta |
|----------|-----------|--------|
| Precipitação | > 20mm | 🌩️ ALERTA DE TEMPESTADE |
| Vento | > 60 km/h | 💨 ALERTA DE VENTO EXTREMO |
| Temperatura | > 38°C | 🔥 ALERTA DE CALOR EXTREMO |
| Temperatura | < 0°C | ❄️ ALERTA DE FRIO EXTREMO |
| Umidade | < 20% | 💧 ALERTA DE AR SECO |
| Normal | - | ✅ Sem risco |

## 📦 Dependências

```
requests==2.31.0
pandas==2.0.0
fastapi==0.104.0
uvicorn==0.24.0
```

Veja `requirements.txt` para versões exatas.

## 🔧 Configuração

As constantes estão definidas no início de `main.py`:

```python
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
CSV_FILE = "clima.csv"
REQUEST_TIMEOUT = 5
```

Para modificar limites de risco, edite o dicionário `RISK_THRESHOLDS`.

## 📊 Armazenamento

Os dados são salvos em `clima.csv` com as seguintes colunas:

```
cidade, pais, estado, latitude, longitude, timezone, 
temperatura_celsius, umidade_porcentagem, chuva_mm, vento_kmh, risco
```

## 🐛 Logs

A API registra eventos em tempo real:

```
INFO:__main__:Buscando coordenadas para: São Paulo
INFO:__main__:Coordenadas encontradas: São Paulo
INFO:__main__:Buscando clima para São Paulo
INFO:__main__:Clima obtido para São Paulo: Sem risco
INFO:__main__:Dados salvos em clima.csv
```

Verifique o nível de log em `main.py` para ajustar verbosidade:
```python
logging.basicConfig(level=logging.INFO)  # DEBUG, INFO, WARNING, ERROR
```

## 🚨 Tratamento de Erros

A API retorna HTTP status codes específicos:

| Status | Motivo |
|--------|--------|
| 200 | Sucesso |
| 400 | Entrada inválida |
| 404 | Cidade não encontrada |
| 500 | Erro interno (salvar dados) |
| 503 | Erro ao chamar API externa |
| 504 | Timeout (serviço lento) |

## 📖 Documentação Interativa

Acesse **http://localhost:8000/docs** (Swagger UI) para testar endpoints interativamente.

Ou **http://localhost:8000/redoc** (ReDoc) para documentação estática.

## 🔄 Fluxo de Requisição

```
1. GET /clima/{cidade}
   ↓
2. Geocoding API → Busca coordenadas
   ↓
3. Forecast API → Busca dados climáticos
   ↓
4. Classificação de risco (local)
   ↓
5. Salva em CSV
   ↓
6. Retorna JSON com dados + alerta
```

## 🛡️ Boas Práticas Implementadas

- ✅ Type hints em todas as funções
- ✅ Logging estruturado
- ✅ Constantes centralizadas
- ✅ Timeout em requisições HTTP
- ✅ Validação de entrada robusta
- ✅ Tratamento específico de exceções
- ✅ Paginação para endpoints pesados
- ✅ Append eficiente em CSV (não recarrega arquivo completo)

## 📝 Exemplo de Uso Completo

```bash
# 1. Iniciar servidor
uvicorn main:app --reload

# 2. Buscar clima em São Paulo (novo terminal)
curl -X GET "http://localhost:8000/clima/São%20Paulo"

# 3. Ver histórico (últimos 5 registros)
curl -X GET "http://localhost:8000/historico?limite=5"

# 4. Acessar documentação interativa
# Abra http://localhost:8000/docs no navegador
```

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Projeto educacional - use livremente.

## 📞 Suporte

Dúvidas sobre a API? Verifique:
- Logs da aplicação (stderr/stdout)
- Documentação Swagger: http://localhost:8000/docs
- Arquivo `requirements.txt` para versões corretas de dependências
