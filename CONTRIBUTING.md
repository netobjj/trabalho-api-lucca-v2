# Guia de Desenvolvimento

## 🚀 Setup Inicial

```bash
# 1. Clonar repositório
git clone <seu-repo>
cd projeto

# 2. Criar venv
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. (Opcional) Instalar dependências de desenvolvimento
pip install pytest pytest-cov pytest-asyncio black flake8 mypy

# 5. Criar .env local (cópia de .env.example)
cp .env.example .env
```

## 🔥 Desenvolvimento

### Executar API em Modo Dev

```bash
uvicorn main:app --reload --log-level info
```

- `--reload`: Reinicia ao detectar mudanças
- `--log-level`: Define nível de log (debug, info, warning, error)
- Acessa em: http://localhost:8000

### Acessar Documentação Interativa

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **OpenAPI JSON:** http://localhost:8000/openapi.json

## 🧪 Testes

### Rodar Testes

```bash
# Todos os testes
pytest

# Apenas um arquivo
pytest tests/test_clima.py

# Com coverage
pytest --cov=main --cov-report=html

# Modo verbose
pytest -v

# Parar no primeiro erro
pytest -x

# Modo watch (rerun ao salvar)
pytest-watch
```

### Estrutura de Testes

```
projeto/
├── tests/
│   ├── __init__.py
│   ├── test_clima.py        # Testes de buscar_clima()
│   ├── test_coordenadas.py  # Testes de buscar_coordenadas()
│   ├── test_risco.py        # Testes de classificar_risco()
│   └── test_api.py          # Testes de endpoints
└── main.py
```

### Exemplo de Teste

```python
# tests/test_clima.py
import pytest
from fastapi.testclient import TestClient
from main import app, classificar_risco

client = TestClient(app)

def test_classificar_risco_sem_alerta():
    resultado = classificar_risco(
        temperatura=25.0,
        umidade=60,
        chuva=0.0,
        vento=10.0
    )
    assert resultado == "Sem risco"

def test_classificar_risco_tempestade():
    resultado = classificar_risco(
        temperatura=25.0,
        umidade=60,
        chuva=25.0,  # > 20
        vento=10.0
    )
    assert resultado == "ALERTA DE TEMPESTADE"

@pytest.mark.asyncio
async def test_endpoint_clima():
    response = client.get("/clima/São Paulo")
    assert response.status_code == 200
    assert response.json()["temperatura_celsius"]
```

## 🔍 Linting e Formatação

### Verificar Código

```bash
# Type checking
mypy main.py

# Lint (encontra problemas)
flake8 main.py --max-line-length=100

# Black (formata código)
black main.py

# Tudo junto
black main.py && flake8 main.py && mypy main.py
```

### Pre-commit Hook (Opcional)

```bash
# Criar hook que roda antes de commit
cat > .git/hooks/pre-commit << 'EOF'
#!/bin/bash
black main.py
flake8 main.py
pytest
EOF

chmod +x .git/hooks/pre-commit
```

## 📝 Adicionar Nova Feature

### 1. Criar Branch

```bash
git checkout -b feature/minha-feature
```

### 2. Escrever Testes (TDD)

```python
# tests/test_minha_feature.py
def test_minha_nova_funcao():
    resultado = minha_nova_funcao("input")
    assert resultado == "output esperado"
```

### 3. Implementar Feature

```python
# main.py
def minha_nova_funcao(input: str) -> str:
    """Descrição breve do que faz."""
    return input.upper()
```

### 4. Passar em Testes

```bash
pytest tests/test_minha_feature.py -v
```

### 5. Commit

```bash
git add main.py tests/test_minha_feature.py
git commit -m "feat: adiciona minha nova função"
```

### 6. Push e PR

```bash
git push origin feature/minha-feature
# Abrir Pull Request no GitHub
```

## 🐛 Debugging

### Usar Print/Logger

```python
import logging

logger = logging.getLogger(__name__)
logger.info(f"Valor de x: {x}")
logger.debug("Mensagem detalhada")
logger.warning("Atenção!")
logger.error("Erro!")
```

### Debugger Interativo (pdb)

```python
import pdb

def minha_funcao(x):
    pdb.set_trace()  # Para aqui e abre debugger
    return x * 2
```

Comandos úteis:
- `n` (next): próxima linha
- `s` (step into): entra em função
- `c` (continue): continua execução
- `l` (list): mostra código
- `p x`: mostra valor de x
- `q` (quit): sai do debugger

### VSCode Debug Config

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "FastAPI",
            "type": "python",
            "request": "launch",
            "module": "uvicorn",
            "args": ["main:app", "--reload"],
            "jinja": true,
            "justMyCode": false
        }
    ]
}
```

## 📊 Estrutura de Commits

Use conventional commits:

```bash
git commit -m "feat: adiciona nova funcionalidade"      # nova feature
git commit -m "fix: corrige bug em classificar_risco"  # bug fix
git commit -m "docs: atualiza README"                   # documentação
git commit -m "refactor: simplifica logica de erro"     # refatoração
git commit -m "test: adiciona testes para clima"       # testes
git commit -m "style: formata código com black"         # formatação
git commit -m "chore: atualiza dependências"            # manutenção
```

## 🚀 Deploy

### Local

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Heroku

```bash
heroku create meu-app-clima
heroku config:set LOG_LEVEL=INFO
git push heroku main
```

### Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY main.py .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

```bash
docker build -t clima-api .
docker run -p 8000:8000 clima-api
```

## 📋 Checklist Antes de PR

- [ ] Código formatado (`black main.py`)
- [ ] Sem problemas de lint (`flake8`)
- [ ] Type hints completos (`mypy`)
- [ ] Testes passando (`pytest`)
- [ ] Cobertura >80% (`pytest --cov`)
- [ ] Mensagem de commit clara
- [ ] Branch atualizado com main
- [ ] Sem conflitos de merge

## 🤝 Convenções do Projeto

### Nomes

- **Funções:** snake_case (`buscar_clima`, `fazer_requisicao`)
- **Classes:** PascalCase (`WeatherAlert`, `ClimateService`)
- **Constantes:** UPPER_SNAKE_CASE (`REQUEST_TIMEOUT`, `CSV_FILE`)
- **Variáveis:** snake_case (`temperatura_celsius`, `umidade_porcentagem`)

### Docstrings

```python
def buscar_clima(cidade: str) -> dict:
    """
    Busca dados climáticos para uma cidade.
    
    Args:
        cidade: Nome da cidade em português
        
    Returns:
        Dicionário com dados climáticos e classificação de risco
        
    Raises:
        HTTPException: Se cidade não for encontrada ou API falhar
    """
```

### Type Hints

```python
from typing import Optional, List, Dict

def processar_dados(
    valores: List[float],
    config: Optional[Dict[str, str]] = None
) -> float:
    """Processa valores numéricos."""
    pass
```

## 📚 Referências Úteis

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [Pytest Docs](https://docs.pytest.org/)
- [Black Formatter](https://black.readthedocs.io/)
- [PEP 8](https://www.python.org/dev/peps/pep-0008/) (Guia de estilo Python)
- [Conventional Commits](https://www.conventionalcommits.org/)

## ❓ FAQ

**P: Como resetar venv?**
```bash
rm -rf .venv
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**P: Como atualizar dependências?**
```bash
pip install --upgrade -r requirements.txt
pip freeze > requirements.txt
```

**P: Como remover uncommitted changes?**
```bash
git checkout .  # Discard all changes
git clean -fd   # Remove untracked files
```

**P: Como ver histórico de commits?**
```bash
git log --oneline
git log --graph --oneline --all
```

**P: Como reverter um commit?**
```bash
git revert <commit-hash>  # Cria novo commit revertendo mudanças
git reset --hard <commit-hash>  # Remove commits (cuidado!)
```
