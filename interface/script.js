// ── State ────────────────────────────────────────────────────────────────────
let rasaUrl = localStorage.getItem('rasa_url') || 'http://localhost:5005';
let senderId = localStorage.getItem('rasa_sender_id');
if (!senderId) {
  senderId = 'user_' + crypto.randomUUID().slice(0, 8);
  localStorage.setItem('rasa_sender_id', senderId);
}

const webhookUrl = () => rasaUrl.replace(/\/$/, '') + '/webhooks/rest/webhook';

// ── DOM refs ──────────────────────────────────────────────────────────────────
const messagesEl  = document.getElementById('messages');
const inputEl     = document.getElementById('input');
const sendBtn     = document.getElementById('sendBtn');
const typingEl    = document.getElementById('typing');
const welcomeEl   = document.getElementById('welcome');
const startDiv    = document.getElementById('startDivider');
const statusDot   = document.getElementById('statusDot');
const statusText  = document.getElementById('statusText');
const endpointLbl = document.getElementById('endpointLabel');

// ── Connection check ──────────────────────────────────────────────────────────
async function checkConnection() {
  try {
    const res = await fetch(
      rasaUrl.replace(/\/$/, '') + '/version',
      { signal: AbortSignal.timeout(3000) }
    );
    if (res.ok) {
      statusDot.style.background = '#000';
      statusText.style.color = '#fff';
      statusText.textContent = '● online';
      return true;
    }
  } catch {}
  statusDot.style.background = '#aaa';
  statusText.style.color = '#aaa';
  statusText.textContent = '● offline';
  return false;
}

function updateEndpointLabel() {
  try { endpointLbl.textContent = new URL(rasaUrl).host; }
  catch { endpointLbl.textContent = rasaUrl; }
}

// ── Message rendering ─────────────────────────────────────────────────────────
function now() {
  return new Date().toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' });
}

function appendMessage(role, text, isError = false) {
  welcomeEl.style.display = 'none';
  startDiv.style.display  = 'block';

  const row = document.createElement('div');
  row.className = `msg-row ${role}`;

  const icon = document.createElement('div');
  icon.className = 'msg-icon';
  icon.textContent = role === 'user' ? '🧑' : '📚';

  const wrap = document.createElement('div');

  const bubble = document.createElement('div');
  bubble.className = 'bubble' + (isError ? ' error' : '');
  bubble.textContent = text;

  const meta = document.createElement('div');
  meta.className = 'bubble-meta';
  meta.textContent = now() + (role === 'user' ? ' · você' : ' · bot');

  wrap.appendChild(bubble);
  wrap.appendChild(meta);
  row.appendChild(icon);
  row.appendChild(wrap);

  messagesEl.insertBefore(row, typingEl);
  scrollBottom();
}

function showTyping(v) {
  typingEl.classList.toggle('visible', v);
  if (v) scrollBottom();
}

function scrollBottom() {
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

// ── Send ──────────────────────────────────────────────────────────────────────
async function send() {
  const text = inputEl.value.trim();
  if (!text) return;

  inputEl.value = '';
  autoResize(inputEl);
  sendBtn.disabled = true;
  appendMessage('user', text);
  showTyping(true);

  try {
    const res = await fetch(webhookUrl(), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ sender: senderId, message: text }),
      signal: AbortSignal.timeout(30000)
    });

    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    showTyping(false);

    if (!data || data.length === 0) {
      appendMessage('bot', '(Bot não respondeu — tente novamente)');
    } else {
      for (let i = 0; i < data.length; i++) {
        if (data[i].text) {
          if (i > 0) await sleep(300);
          appendMessage('bot', data[i].text);
        }
      }
    }
  } catch (e) {
    showTyping(false);
    const msg = e.name === 'TimeoutError'
      ? 'Timeout: Rasa demorou mais de 5 segundos.'
      : 'Não foi possível conectar ao Rasa. Verifique se o servidor está rodando.';
    appendMessage('bot', msg, true);
    checkConnection();
  } finally {
    sendBtn.disabled = false;
    inputEl.focus();
  }
}

function sendQuick(text) {
  inputEl.value = text;
  send();
}

function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

// ── Input helpers ─────────────────────────────────────────────────────────────
function handleKey(e) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    send();
  }
}

function autoResize(el) {
  el.style.height = 'auto';
  el.style.height = Math.min(el.scrollHeight, 100) + 'px';
}

// ── Clear ─────────────────────────────────────────────────────────────────────
function clearChat() {
  const rows = messagesEl.querySelectorAll('.msg-row:not(#typing)');
  rows.forEach(r => r.remove());
  welcomeEl.style.display = 'flex';
  startDiv.style.display  = 'none';
  senderId = 'user_' + crypto.randomUUID().slice(0, 8);
  localStorage.setItem('rasa_sender_id', senderId);
}

// ── Modal ─────────────────────────────────────────────────────────────────────
function openModal() {
  document.getElementById('rasaUrlInput').value = rasaUrl;
  document.getElementById('modal').classList.add('open');
}
function closeModal() {
  document.getElementById('modal').classList.remove('open');
}
function saveConfig() {
  const val = document.getElementById('rasaUrlInput').value.trim();
  if (val) {
    rasaUrl = val;
    localStorage.setItem('rasa_url', rasaUrl);
    updateEndpointLabel();
    checkConnection();
  }
  closeModal();
}

document.getElementById('modal').addEventListener('click', e => {
  if (e.target === document.getElementById('modal')) closeModal();
});

// ── Init ──────────────────────────────────────────────────────────────────────
updateEndpointLabel();
checkConnection();
setInterval(checkConnection, 30000);
inputEl.focus();
