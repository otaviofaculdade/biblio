from typing import Any, Text, Dict, List
import requests
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Integração com a API pública do Open Library — sem autenticação necessária
ENDPOINT_API = "https://openlibrary.org/search.json"


def exibir_resultados(docs: list, limite: int = 5) -> str:
    """Organiza e retorna os livros encontrados pela API."""
    if not docs:
        return None

    saida = ""
    for i, doc in enumerate(docs[:limite]):
        nome_livro = doc.get("title", "Título não disponível")
        autores = ", ".join(doc.get("author_name", ["Autor não informado"]))
        ano = doc.get("first_publish_year", "Ano não disponível")
        saida += f"{i+1}. {nome_livro} — {autores} ({ano})\n"

    return saida


class ActionPesquisarTitulo(Action):

    def name(self) -> Text:
        return "action_pesquisar_titulo"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        # Recupera o slot; se vazio, pede ao usuário
        nome_livro = tracker.get_slot("nome_livro")

        if not nome_livro:
            dispatcher.utter_message(text="Me diga o título do livro que você quer encontrar.")
            return []

        try:
            resposta = requests.get(ENDPOINT_API, params={"title": nome_livro, "limit": 5})
            dados = resposta.json()
            docs = dados.get("docs", [])
            resultados = exibir_resultados(docs)

            if resultados:
                mensagem = f"Localizei os seguintes títulos para \"{nome_livro}\":\n\n{resultados}"
            else:
                mensagem = f"Não foi possível encontrar nenhum livro com o título \"{nome_livro}\". Tente um título diferente."

        except Exception as e:
            print(f"Falha na consulta à API: {e}")
            mensagem = "Houve um problema ao realizar a pesquisa. Por favor, tente novamente."

        dispatcher.utter_message(text=mensagem)
        return []


class ActionPesquisarAutor(Action):

    def name(self) -> Text:
        return "action_pesquisar_autor"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        # Recupera o slot; se vazio, pede ao usuário
        nome_autor = tracker.get_slot("nome_autor")

        if not nome_autor:
            dispatcher.utter_message(text="Qual é o nome do autor que você está procurando?")
            return []

        try:
            resposta = requests.get(ENDPOINT_API, params={"author": nome_autor, "limit": 5})
            dados = resposta.json()
            docs = dados.get("docs", [])
            resultados = exibir_resultados(docs)

            if resultados:
                mensagem = f"Encontrei as seguintes obras de \"{nome_autor}\":\n\n{resultados}"
            else:
                mensagem = f"Não localizei nenhuma obra de \"{nome_autor}\". Verifique o nome do autor e tente novamente."

        except Exception as e:
            print(f"Falha na consulta à API: {e}")
            mensagem = "Houve um problema ao realizar a pesquisa. Por favor, tente novamente."

        dispatcher.utter_message(text=mensagem)
        return []


class ActionPesquisarTema(Action):

    def name(self) -> Text:
        return "action_pesquisar_tema"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        # Recupera o slot; se vazio, pede ao usuário
        categoria = tracker.get_slot("categoria")

        if not categoria:
            dispatcher.utter_message(text="Sobre qual tema ou categoria você gostaria de pesquisar?")
            return []

        try:
            resposta = requests.get(ENDPOINT_API, params={"subject": categoria, "limit": 5})
            dados = resposta.json()
            docs = dados.get("docs", [])
            resultados = exibir_resultados(docs)

            if resultados:
                mensagem = f"Veja os títulos que encontrei sobre \"{categoria}\":\n\n{resultados}"
            else:
                mensagem = f"Não encontrei livros relacionados a \"{categoria}\". Tente uma categoria diferente."

        except Exception as e:
            print(f"Falha na consulta à API: {e}")
            mensagem = "Houve um problema ao realizar a pesquisa. Por favor, tente novamente."

        dispatcher.utter_message(text=mensagem)
        return []
