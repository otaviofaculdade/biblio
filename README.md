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
- Ambiente conda com Rasa instalado

---

## Como executar

Abra dois terminais na pasta do projeto com o ambiente conda com Rasa instalado e ative-os:

```bash
conda activate <ambiente>
```

**Terminal 1 — servidor de ações:**
```bash
rasa run actions
```

**Terminal 2 — chat:**
```bash
rasa shell
```

---

## Como treinar

```bash
rasa train
```

O modelo treinado será salvo na pasta `models/`.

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
├── actions/actions.py     # Ações customizadas (consulta à API)
├── data/
│   ├── nlu.yml            # Exemplos de treinamento
│   ├── stories.yml        # Fluxos de conversa
│   └── rules.yml          # Regras fixas
├── models/                # Modelos treinados
├── config.yml             # Configuração do pipeline (idioma: pt)
└── domain.yml             # Intenções, entidades, slots e respostas
```
