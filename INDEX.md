# 📚 Índice de Documentação

## 🎯 Rápido Acesso

**Novo no projeto?** Comece por:
1. [README.md](README.md) — Visão geral e quickstart
2. [EXAMPLES.md](EXAMPLES.md) — Exemplos práticos de uso
3. [CONTRIBUTING.md](CONTRIBUTING.md) — Como desenvolver

**Desenvolvendo?** Consulte:
- [TECHNICAL.md](TECHNICAL.md) — Arquitetura e funções
- [CONTRIBUTING.md](CONTRIBUTING.md) — Setup e testing

---

## 📖 Documentação Completa

### 📋 [README.md](README.md)
**Tamanho:** 6.2 KB | **Público:** Todos

Guia de usuário da API:
- ✅ Visão geral e características
- ✅ Instalação e quickstart
- ✅ Documentação de endpoints (GET /clima, GET /historico)
- ✅ Tabela de classificação de riscos
- ✅ Exemplos simples com curl

**Quando ler:**
- Primeira vez usando a API
- Precisa entender endpoints
- Quer ver exemplos rápidos

---

### 🚀 [EXAMPLES.md](EXAMPLES.md)
**Tamanho:** 9.6 KB | **Público:** Todos

Casos de uso e exemplos código:
- ✅ 10 exemplos práticos (curl, Python, Pandas)
- ✅ Script de monitoramento de múltiplas cidades
- ✅ Análise de histórico com Pandas
- ✅ Tratamento robusto de erros
- ✅ Testes com pytest
- ✅ Script bash de teste completo
- ✅ Dicas e boas práticas

**Quando ler:**
- Quer integrar a API em seu código
- Precisa de exemplo em linguagem específica
- Desenvolve ferramenta que usa o clima
- Quer ver como testar

---

### 🔧 [TECHNICAL.md](TECHNICAL.md)
**Tamanho:** 8.5 KB | **Público:** Desenvolvedores

Documentação técnica aprofundada:
- ✅ Arquitetura em camadas
- ✅ Detalhes de cada função (parâmetros, retorno, exceções)
- ✅ Fluxo de dados completo
- ✅ Validações e tratamento de erros
- ✅ Constants e configuração
- ✅ Testabilidade e performance
- ✅ Melhorias futuras

**Quando ler:**
- Contribuindo com novo código
- Quer entender fluxo interno
- Precisa debugar algo
- Planeja refatoração
- Quer otimizar performance

---

### 🤝 [CONTRIBUTING.md](CONTRIBUTING.md)
**Tamanho:** 7.7 KB | **Público:** Desenvolvedores

Guia de desenvolvimento:
- ✅ Setup inicial (venv, dependências)
- ✅ Executar em modo desenvolvimento
- ✅ Rodar testes (pytest, coverage)
- ✅ Linting e formatação (black, flake8, mypy)
- ✅ Convenções de código
- ✅ Processo de PR (TDD)
- ✅ Debugging interativo
- ✅ Deploy (local, Heroku, Docker)
- ✅ Checklist antes de PR
- ✅ FAQ e troubleshooting

**Quando ler:**
- Configurando ambiente dev
- Criando nova feature
- Precisa rodar testes
- Debugando problema
- Deployando em produção
- Fazendo primeiro commit

---

### 🐍 [main.py](main.py)
**Tamanho:** 6.8 KB | **Linguagem:** Python 3.11+

Código-fonte da API:
- ✅ 40 linhas: Imports, constantes, app FastAPI
- ✅ 11 linhas: `fazer_requisicao()` — HTTP centralizado
- ✅ 41 linhas: `buscar_coordenadas()` — Geocoding
- ✅ 11 linhas: `classificar_risco()` — Lógica de alerta
- ✅ 44 linhas: `buscar_clima()` — Orquestrador
- ✅ 8 linhas: `salvar_csv()` — Append eficiente
- ✅ 11 linhas: `ler_csv_seguro()` — Leitura segura com paginação
- ✅ 17 linhas: 3 rotas FastAPI

**Qualidade:**
- ✅ Type hints completos
- ✅ Logging estruturado
- ✅ Tratamento robusto de erros
- ✅ Constantes centralizadas
- ✅ ~200 linhas total

---

### 📦 [requirements.txt](requirements.txt)
**Tamanho:** 88 bytes | **Versões:** Pinned

Dependências Python:
```
requests==2.31.0
pandas==2.0.3
fastapi==0.104.1
uvicorn==0.24.0
python-multipart==0.0.6
```

**Para instalar:**
```bash
pip install -r requirements.txt
```

---

### 🔐 [.env.example](.env.example)
**Tamanho:** 308 bytes | **Formato:** Key=Value

Configurações de exemplo:
- LOG_LEVEL, REQUEST_TIMEOUT
- URLs das APIs
- Limites de risco
- Database (futuro)

**Como usar:**
```bash
cp .env.example .env
# Editar valores conforme necessário
```

---

### 🚫 [.gitignore](.gitignore)
**Tamanho:** 432 bytes | **Formato:** Glob patterns

Arquivos ignorados por git:
- `__pycache__/`, `*.pyc`
- `.venv/`, `venv/`
- `.env` (segredos)
- `*.csv`, `*.db` (dados)
- `.idea/`, `.vscode/` (IDE)
- `.pytest_cache/`, `htmlcov/` (testing)

---

## 🗂️ Estrutura do Projeto

```
projeto/
├── main.py                 # API FastAPI (código-fonte)
├── requirements.txt        # Dependências Python
├── .env.example           # Configuração de exemplo
├── .gitignore             # Arquivos ignorados por git
│
├── README.md              # 📖 Guia de usuário (comece aqui)
├── TECHNICAL.md           # 🔧 Documentação técnica
├── EXAMPLES.md            # 🚀 Exemplos práticos
├── CONTRIBUTING.md        # 🤝 Guia de desenvolvimento
├── INDEX.md               # 📚 Este arquivo (mapa)
│
├── clima.csv              # 📊 Dados climáticos (gerado)
└── .venv/                 # 🐍 Virtual environment (criado)
```

---

## 🎓 Plano de Leitura

### Para Usuários Finais
1. README.md (5 min)
2. EXAMPLES.md - Seções 1-5 (10 min)
3. Testar em http://localhost:8000/docs (5 min)

### Para Desenvolvedores Novos
1. README.md (5 min)
2. CONTRIBUTING.md - "Setup Inicial" (10 min)
3. main.py (15 min - ler código)
4. TECHNICAL.md (20 min)
5. EXAMPLES.md - Testes (10 min)

### Para Contribuidores
1. CONTRIBUTING.md (20 min - todo)
2. TECHNICAL.md (20 min)
3. main.py (estudar uma função)
4. Escrever teste
5. Implementar feature
6. Fazer PR

### Para DevOps/SRE
1. CONTRIBUTING.md - "Deploy" (10 min)
2. README.md - Configuração (5 min)
3. TECHNICAL.md - Performance (10 min)

---

## 🔍 Busca Rápida

| Preciso... | Veja... |
|-----------|---------|
| Instalar | README.md, CONTRIBUTING.md |
| Usar a API | EXAMPLES.md |
| Entender endpoints | README.md, TECHNICAL.md |
| Debugar erro | TECHNICAL.md, CONTRIBUTING.md |
| Contribuir código | CONTRIBUTING.md |
| Entender arquitetura | TECHNICAL.md, main.py |
| Deploy produção | CONTRIBUTING.md |
| Rodar testes | CONTRIBUTING.md |
| Ver exemplo código | EXAMPLES.md |
| Configurar env | .env.example, README.md |

---

## 📊 Estatísticas

| Item | Tamanho | Linhas |
|------|---------|--------|
| main.py | 6.8 KB | 206 |
| README.md | 6.2 KB | 252 |
| TECHNICAL.md | 8.5 KB | 347 |
| EXAMPLES.md | 9.6 KB | 459 |
| CONTRIBUTING.md | 7.7 KB | 396 |
| requirements.txt | 88 B | 5 |
| Total docs | 40.5 KB | 1,854 |
| **Total projeto** | **~48 KB** | **~2,060** |

---

## ✅ Checklist de Documentação

- ✅ README.md — Visão geral, instalação, endpoints
- ✅ TECHNICAL.md — Arquitetura, funções, fluxo
- ✅ EXAMPLES.md — 10 exemplos práticos
- ✅ CONTRIBUTING.md — Setup, testes, deploy
- ✅ requirements.txt — Dependências
- ✅ .env.example — Configurações
- ✅ .gitignore — Versionamento
- ✅ Type hints em main.py
- ✅ Logging estruturado
- ✅ Docstrings (brevemente)

---

## 🚀 Próximas Melhorias Documentação

- [ ] Tutoriais em vídeo
- [ ] Diagramas de fluxo (Mermaid)
- [ ] API OpenAPI schema (auto-gerado)
- [ ] Postman collection
- [ ] Benchmark de performance
- [ ] FAQ expandido
- [ ] Troubleshooting guide
- [ ] Changelog/History

---

## 📞 Suporte

**Dúvida sobre a API?** → Veja [README.md](README.md)  
**Quer exemplos?** → Veja [EXAMPLES.md](EXAMPLES.md)  
**Desenvolvendo?** → Veja [CONTRIBUTING.md](CONTRIBUTING.md)  
**Entender internals?** → Veja [TECHNICAL.md](TECHNICAL.md)  

---

**Última atualização:** 2026-05-28  
**Versão:** 2.0  
**Status:** ✅ Documentação Completa
