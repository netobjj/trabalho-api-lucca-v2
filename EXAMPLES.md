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
    }
  ]
}
```

---

### 4. Buscar com Python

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
```

---

### 5. Script Monitorar Múltiplas Cidades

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
    
    with open('alertas.json', 'w') as f:
        json.dump(alertas, f, indent=2)
    
    return alertas

if __name__ == "__main__":
    monitorar_cidades()
```

---

### 6. Tratamento de Erros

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
        
        if response.status_code == 400:
            print(f"❌ Entrada inválida: {cidade}")
            return None
        elif response.status_code == 404:
            print(f"❌ Cidade não encontrada: {cidade}")
            return None
        elif response.status_code == 504:
            print(f"⏱️ Serviço lento (timeout)")
            return None
        elif response.status_code == 200:
            return response.json()
            
    except requests.exceptions.Timeout:
        print(f"⏱️ Requisição expirou após 10s")
        return None
    except RequestException as e:
        print(f"❌ Erro: {str(e)}")
        return None

dados = buscar_clima_seguro("São Paulo")
if dados:
    print(f"✅ {dados['cidade']}: {dados['temperatura_celsius']}°C")
```

---

## 🎯 Dicas Práticas

✅ Sempre use tratamento de erro  
✅ Valide entrada de usuário  
✅ Use paginação para grandes volumes  
✅ Respeite timeouts  
✅ Monitore logs da API
