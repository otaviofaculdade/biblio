# Acervo Digital — Assistente de Biblioteca

Chatbot desenvolvido com Rasa para pesquisa de livros na API pública do Open Library. Permite buscar títulos por nome do livro, autor ou categoria.

---

## Como funciona

O bot identifica a intenção do usuário (pesquisa por título, autor ou tema) e extrai a entidade correspondente da mensagem. Em seguida, consulta a API do Open Library e retorna até 5 resultados.

**Intenções suportadas:**
- `cumprimento` — saudações (oi, olá, bom dia…)
- `pesquisar_titulo` — busca por título do livro
- `pesquisar_autor` — busca por nome do autor
- `pesquisar_tema` — busca por categoria ou assunto
- `encerramento` — despedidas (tchau, obrigado…)

---

## Requisitos

- Python 3.8+
- Rasa 3.1
- Streamlit (`pip install streamlit`)
- Ambiente conda com Rasa instalado

---

## Como executar

O modelo já está incluído na pasta `models/` — não é necessário treinar ao clonar o repositório.

Ative o ambiente conda e abra os terminais na pasta do projeto:

```bash
conda activate <ambiente>
```

**Terminal 1 — servidor de ações:**
```bash
rasa run actions
```

**Terminal 2 — servidor Rasa com API:**
```bash
rasa run --enable-api --cors "*"
```

### Opção A — Interface Streamlit

**Terminal 3:**
```bash
cd interface
python -m streamlit run app.py
```

Acesse `http://localhost:8501` no navegador.

### Opção B — Interface HTML

Abra o arquivo `interface/index.html` diretamente no navegador.

---

## Como treinar

Retreine apenas se alterar os dados de treinamento (`nlu.yml`, `stories.yml` ou `domain.yml`):

```bash
rasa train
```

O novo modelo será salvo na pasta `models/`.

---

## Exemplos de uso

| O que digitar | O que o bot faz |
|---|---|
| `oi` | Saúda e apresenta as opções |
| `procuro pelo título Vidas Secas` | Busca livros com esse título |
| `quero livros de Clarice Lispector` | Busca obras desse autor |
| `quero livros sobre poesia` | Busca livros dessa categoria |
| `tchau` | Encerra a conversa |

---

## Estrutura do projeto

```
biblio_rasa/
├── actions/actions.py        # Ações customizadas (consulta à API)
├── data/
│   ├── nlu.yml               # Exemplos de treinamento
│   ├── stories.yml           # Fluxos de conversa
│   └── rules.yml             # Regras fixas
├── interface/
│   ├── app.py                # Interface Streamlit
│   ├── index.html            # Interface HTML
│   ├── style.css             # Estilos da interface HTML
│   └── script.js             # Lógica da interface HTML
├── models/                   # Modelos treinados
├── config.yml                # Configuração do pipeline (idioma: pt)
└── domain.yml                # Intenções, entidades, slots e respostas
```
