# Exemplos de Uso

## 📋 Casos de Uso Comuns

### 1. Verificar Clima de uma Cidade

```bash
curl -X GET "http://localhost:8000/clima/Rio%20de%20Janeiro"
```

**Resposta:**
```json
{
  "cidade": "Rio de Janeiro",
  "pais": "Brazil",
  "estado": "Rio de Janeiro",
  "latitude": -22.9068,
  "longitude": -43.1729,
  "timezone": "America/Sao_Paulo",
  "temperatura_celsius": 32.5,
  "umidade_porcentagem": 72,
  "chuva_mm": 5.2,
  "vento_kmh": 25.3,
  "risco": "Sem risco"
}
```

---

### 2. Buscar Clima com Alerta Ativado

```bash
curl -X GET "http://localhost:8000/clima/Moscow"
```

**Resposta (alerta de frio):**
```json
{
  "cidade": "Moscow",
  "pais": "Russia",
  "estado": "Moskva",
  "latitude": 55.7558,
  "longitude": 37.6173,
  "timezone": "Europe/Moscow",
  "temperatura_celsius": -15.0,
  "umidade_porcentagem": 85,
  "chuva_mm": 0.0,
  "vento_kmh": 8.0,
  "risco": "ALERTA DE FRIO EXTREMO"
}
```

---

### 3. Obter Últimos 5 Registros do Histórico

```bash
curl -X GET "http://localhost:8000/historico?limite=5&offset=0"
```

**Resposta:**
```json
{
  "total": 5,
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
    },
    {
      "cidade": "Rio de Janeiro",
      "pais": "Brazil",
      "estado": "Rio de Janeiro",
      "latitude": -22.9068,
      "longitude": -43.1729,
      "timezone": "America/Sao_Paulo",
      "temperatura_celsius": 32.5,
      "umidade_porcentagem": 72,
      "chuva_mm": 5.2,
      "vento_kmh": 25.3,
      "risco": "Sem risco"
    }
  ]
}
```

---

### 4. Paginar Histórico (Próximos 5 Registros)

```bash
curl -X GET "http://localhost:8000/historico?limite=5&offset=5"
```

Retorna registros de índice 5-9.

---

### 5. Buscar com Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Buscar clima
response = requests.get(f"{BASE_URL}/clima/Tokyo")
dados = response.json()
print(f"Temperatura: {dados['temperatura_celsius']}°C")
print(f"Alerta: {dados['risco']}")

# Obter histórico
historico = requests.get(f"{BASE_URL}/historico?limite=10")
registros = historico.json()
print(f"Total de consultas: {registros['total']}")
for registro in registros['dados']:
    print(f"  - {registro['cidade']}: {registro['temperatura_celsius']}°C")
```

---

### 6. Script Monitorar Múltiplas Cidades

```python
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"
CIDADES = ["São Paulo", "Rio de Janeiro", "Brasília", "Salvador"]

def monitorar_cidades():
    alertas = []
    
    for cidade in CIDADES:
        try:
            response = requests.get(f"{BASE_URL}/clima/{cidade}")
            dados = response.json()
            
            if dados['risco'] != 'Sem risco':
                alertas.append({
                    'cidade': dados['cidade'],
                    'alerta': dados['risco'],
                    'temperatura': dados['temperatura_celsius'],
                    'timestamp': datetime.now().isoformat()
                })
                print(f"⚠️ {dados['cidade']}: {dados['risco']}")
            else:
                print(f"✅ {dados['cidade']}: Clima normal")
                
        except Exception as e:
            print(f"❌ {cidade}: {str(e)}")
    
    # Salvar alertas em JSON
    with open('alertas.json', 'w') as f:
        json.dump(alertas, f, indent=2)
    
    return alertas

if __name__ == "__main__":
    monitorar_cidades()
```

---

### 7. Análise de Histórico com Pandas

```python
import requests
import pandas as pd

BASE_URL = "http://localhost:8000"

# Carregar histórico completo
resposta = requests.get(f"{BASE_URL}/historico?limite=1000&offset=0")
dados = resposta.json()

# Converter para DataFrame
df = pd.DataFrame(dados['dados'])

# Análises
print("=== Análise de Histórico ===")
print(f"Total de consultas: {len(df)}")
print(f"Cidades únicas: {df['cidade'].nunique()}")

# Temperatura média por cidade
temp_media = df.groupby('cidade')['temperatura_celsius'].mean()
print(f"\nTemperatura Média por Cidade:")
print(temp_media)

# Alertas por tipo
alertas = df[df['risco'] != 'Sem risco']
print(f"\nDistribuição de Alertas:")
print(alertas['risco'].value_counts())

# Cidade com maior temperatura
max_temp = df.loc[df['temperatura_celsius'].idxmax()]
print(f"\nTemperatura mais alta: {max_temp['cidade']} ({max_temp['temperatura_celsius']}°C)")

# Cidade com menor temperatura
min_temp = df.loc[df['temperatura_celsius'].idxmin()]
print(f"Temperatura mais baixa: {min_temp['cidade']} ({min_temp['temperatura_celsius']}°C)")
```

---

### 8. Tratamento de Erros

```python
import requests
from requests.exceptions import RequestException

BASE_URL = "http://localhost:8000"

def buscar_clima_seguro(cidade):
    try:
        response = requests.get(
            f"{BASE_URL}/clima/{cidade}",
            timeout=10
        )
        
        # Verificar status HTTP
        if response.status_code == 400:
            print(f"❌ Entrada inválida: {cidade}")
            return None
        elif response.status_code == 404:
            print(f"❌ Cidade não encontrada: {cidade}")
            return None
        elif response.status_code == 504:
            print(f"⏱️ Serviço lento (timeout)")
            return None
        elif response.status_code == 503:
            print(f"❌ Serviço indisponível")
            return None
        elif response.status_code == 200:
            return response.json()
        else:
            print(f"❌ Erro: HTTP {response.status_code}")
            return None
            
    except requests.exceptions.Timeout:
        print(f"⏱️ Requisição expirou após 10s")
        return None
    except requests.exceptions.ConnectionError:
        print(f"❌ Erro de conexão")
        return None
    except RequestException as e:
        print(f"❌ Erro: {str(e)}")
        return None

# Uso
dados = buscar_clima_seguro("São Paulo")
if dados:
    print(f"✅ {dados['cidade']}: {dados['temperatura_celsius']}°C")
```

---

### 9. Integração com FastAPI Client (httpx)

```python
import httpx
import asyncio

async def buscar_multiplos():
    """Buscar clima de múltiplas cidades em paralelo"""
    cidades = ["São Paulo", "Rio de Janeiro", "Brasília"]
    
    async with httpx.AsyncClient() as client:
        tasks = [
            client.get(f"http://localhost:8000/clima/{cidade}")
            for cidade in cidades
        ]
        respostas = await asyncio.gather(*tasks)
        
        for resposta in respostas:
            dados = resposta.json()
            print(f"{dados['cidade']}: {dados['risco']}")

# Executar
asyncio.run(buscar_multiplos())
```

---

### 10. Validação com PyTest

```python
import pytest
import requests
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["mensagem"]

def test_clima_valido():
    response = client.get("/clima/São Paulo")
    assert response.status_code == 200
    dados = response.json()
    assert "cidade" in dados
    assert "risco" in dados
    assert dados["temperatura_celsius"] is not None

def test_clima_invalido():
    response = client.get("/clima/")
    assert response.status_code == 404  # FastAPI route not found

def test_clima_vazio():
    response = client.get("/clima/%20")  # Apenas espaços
    assert response.status_code == 400

def test_historico_limite():
    response = client.get("/historico?limite=10&offset=0")
    assert response.status_code == 200
    assert response.json()["total"] <= 10

def test_historico_offset():
    response1 = client.get("/historico?limite=5&offset=0")
    response2 = client.get("/historico?limite=5&offset=5")
    assert response1.json()["dados"] != response2.json()["dados"]
```

---

## 🎯 Dicas e Boas Práticas

### ✅ Sempre Use Tratamento de Erro

```python
try:
    response = requests.get(url)
    dados = response.json()
except requests.exceptions.Timeout:
    print("Timeout - tente novamente")
except requests.exceptions.RequestException as e:
    print(f"Erro de conexão: {e}")
```

### ✅ Valide Entrada de Usuário

```python
cidade = input("Digite a cidade: ").strip()
if not cidade:
    print("Erro: cidade não pode estar vazia")
    exit(1)
```

### ✅ Use Paginação para Grandes Volumes

```python
# ❌ Evitar
historico = requests.get("/historico")  # Carrega TUDO

# ✅ Melhor
historico = requests.get("/historico?limite=100&offset=0")
```

### ✅ Respeite Timeouts

```python
# ❌ Sem timeout (pode ficar pendurado)
requests.get(url)

# ✅ Com timeout
requests.get(url, timeout=5)
```

### ✅ Monitore Logs

```bash
# Terminal 1: Rodando a API
uvicorn main:app --reload

# Terminal 2: Veja os logs em tempo real
tail -f app.log
```

---

## 🧪 Script de Teste Completo

```bash
#!/bin/bash

echo "🧪 Testando API de Clima..."

echo -e "\n1. Status da API"
curl -s http://localhost:8000/ | jq .

echo -e "\n2. Clima em São Paulo"
curl -s "http://localhost:8000/clima/São Paulo" | jq .

echo -e "\n3. Clima em Tokyo"
curl -s "http://localhost:8000/clima/Tokyo" | jq .

echo -e "\n4. Histórico (5 últimos)"
curl -s "http://localhost:8000/historico?limite=5" | jq .

echo -e "\n5. Teste de erro (cidade vazia)"
curl -s "http://localhost:8000/clima/%20" | jq .

echo -e "\n✅ Testes completos!"
```

Salve como `test_api.sh` e execute:
```bash
chmod +x test_api.sh
./test_api.sh
```
