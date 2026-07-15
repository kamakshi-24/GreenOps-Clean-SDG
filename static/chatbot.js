const chatbotToggle = document.getElementById('chatbotToggle');
const chatbotPanel = document.getElementById('chatbotPanel');
const chatbotClose = document.getElementById('chatbotClose');
const chatbotForm = document.getElementById('chatbotForm');
const chatbotInput = document.getElementById('chatbotInput');
const chatbotMessages = document.getElementById('chatbotMessages');

const initialMessages = [
  { role: 'bot', text: 'Hello! I am GreenOps AI — your sustainability assistant for plastic waste-to-energy planning.' },
  { role: 'bot', text: 'I help you explore process scenarios, understand energy and climate impacts, and learn how this project supports SDG 13: Climate Action.' },
];

function addMessage(role, text) {
  const message = document.createElement('div');
  message.className = `chatbot-message ${role}`;
  message.innerText = text;
  chatbotMessages.appendChild(message);
  chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
}

function addInitialMessages() {
  chatbotMessages.innerHTML = '';
  initialMessages.forEach(msg => addMessage(msg.role, msg.text));
}

chatbotToggle.addEventListener('click', () => {
  chatbotPanel.classList.toggle('open');
  addInitialMessages();
});

chatbotClose.addEventListener('click', () => chatbotPanel.classList.remove('open'));

chatbotForm.addEventListener('submit', event => {
  event.preventDefault();
  const text = chatbotInput.value.trim();
  if (!text) return;
  addMessage('user', text);
  chatbotInput.value = '';
  setTimeout(() => {
    const response = generateResponse(text);
    addMessage('bot', response);
  }, 550);
});

function generateResponse(text) {
  const normalized = text.toLowerCase();
  if (normalized.includes('sdg') || normalized.includes('sustainable')) {
    return 'GreenOps AI supports SDG 13 by helping you evaluate process conditions that reduce climate impact and improve energy efficiency.';
  }
  if (normalized.includes('scenario') || normalized.includes('compare')) {
    return 'Use the Scenario Lab to compare two operating configurations and discover which one is more sustainable based on score and climate index.';
  }
  if (normalized.includes('what') && normalized.includes('do')) {
    return 'I help simulate plastic gasification parameters, score performance, and provide explainable recommendations for sustainable operation.';
  }
  if (normalized.includes('dashboard')) {
    return 'The Executive Dashboard summarizes the current simulated system health, energy potential, syngas index, and recommendations.';
  }
  if (normalized.includes('digital twin')) {
    return 'The Digital Twin page visualizes a simplified process funnel and shows the simulated state of the waste-to-energy chain.';
  }
  return 'This is a prototype assistant. Ask me about the simulator, the dashboard, SDG 13, or scenario comparison.';
}

addInitialMessages();
