import streamlit as st
import requests
import uuid

RASA_URL = 'http://localhost:5005/webhooks/rest/webhook'

st.set_page_config(page_title='Acervo Digital', page_icon='📚', layout='centered')

# Estilo preto e branco simples
st.markdown("""
    <style>
        /* Fundo geral */
        body, .stApp { background-color: #ffffff !important; color: #000000 !important; }

        /* Barra do topo e rodapé do Streamlit */
        header[data-testid="stHeader"] { background-color: #ffffff !important; }
        footer, .stBottom, [data-testid="stBottom"] { background-color: #ffffff !important; }
        [data-testid="stBottom"] > div { background-color: #ffffff !important; }

        /* Toolbar */
        [data-testid="stToolbar"] { background: #ffffff !important; }

        /* Input de chat */
        [data-testid="stChatInput"] { background: #ffffff !important; border: 1px solid #000 !important; border-radius: 0 !important; }
        [data-testid="stChatInput"] textarea { color: #000 !important; background: #ffffff !important; font-family: monospace; }
        [data-testid="stChatInputSubmitButton"] button { background: #000 !important; color: #fff !important; border-radius: 0 !important; }

        /* Mensagens */
        [data-testid="stChatMessage"] { background: #ffffff !important; border: 1px solid #000 !important; border-radius: 0 !important; color: #000 !important; }
        [data-testid="stChatMessage"] p { color: #000 !important; }

        /* Botão limpar */
        .stButton > button { background: #000 !important; color: #fff !important; border: 1px solid #000 !important; border-radius: 0 !important; font-family: monospace; }
        .stButton > button:hover { background: #333 !important; }

        /* Título */
        h1 { font-family: monospace; border-bottom: 2px solid #000; padding-bottom: 8px; color: #000 !important; }

        /* Remover decorações extras */
        #MainMenu, [data-testid="stDecoration"] { display: none; }
    </style>
""", unsafe_allow_html=True)

st.title('Acervo Digital')
st.caption('Encontre livros por título, autor ou categoria — powered by Rasa + Open Library')

# Inicializa estado da sessão
if 'sender_id' not in st.session_state:
    st.session_state.sender_id = str(uuid.uuid4())

if 'messages' not in st.session_state:
    st.session_state.messages = []

# Exibe histórico
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(msg['content'])

# Campo de entrada
if prompt := st.chat_input('Digite sua mensagem...'):
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    with st.chat_message('user'):
        st.markdown(prompt)

    try:
        response = requests.post(
            RASA_URL,
            json={'sender': st.session_state.sender_id, 'message': prompt},
            timeout=30
        )
        bot_msgs = response.json()

        if bot_msgs:
            for bot_msg in bot_msgs:
                text = bot_msg.get('text', '')
                if text:
                    st.session_state.messages.append({'role': 'assistant', 'content': text})
                    with st.chat_message('assistant'):
                        st.markdown(text)
        else:
            st.session_state.messages.append({'role': 'assistant', 'content': '(Bot não respondeu)'})
            with st.chat_message('assistant'):
                st.markdown('(Bot não respondeu)')

    except requests.exceptions.ConnectionError:
        st.error('Não foi possível conectar ao Rasa. Verifique se o servidor está rodando.')
    except requests.exceptions.Timeout:
        st.error('Timeout: o Rasa demorou mais de 30 segundos para responder.')

# Botão limpar
if st.button('Limpar conversa'):
    st.session_state.messages = []
    st.session_state.sender_id = str(uuid.uuid4())
    st.rerun()
