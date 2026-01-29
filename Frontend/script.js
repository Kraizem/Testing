// DentAI - Main Script

const API_BASE_URL = 'http://localhost:8001';
const SESSION_ID = crypto.randomUUID();

document.addEventListener('DOMContentLoaded', () => {
    console.log('DentAI loaded successfully!');
    console.log('Session ID:', SESSION_ID);

    // Chat Widget Elements
    const chatToggle = document.getElementById('chat-toggle');
    const chatWindow = document.getElementById('chat-window');
    const chatClose = document.getElementById('chat-close');
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const chatMessages = document.getElementById('chat-messages');

    // Toggle Chat Window
    chatToggle.addEventListener('click', () => {
        chatWindow.classList.toggle('active');
        if (chatWindow.classList.contains('active')) {
            chatInput.focus();
        }
    });

    // Close Chat Window
    chatClose.addEventListener('click', () => {
        chatWindow.classList.remove('active');
    });

    // Handle Message Submit
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const message = chatInput.value.trim();
        if (!message) return;

        // Add user message
        addMessage(message, 'user');
        chatInput.value = '';
        chatInput.disabled = true;

        // Show typing indicator
        showTypingIndicator();

        // Call backend API
        await fetchBotResponse(message);
    });

    // Fetch response from LangChain backend
    async function fetchBotResponse(message) {
        try {
            const response = await fetch(`${API_BASE_URL}/api/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Accept': 'application/json'
                },
                body: JSON.stringify({
                    message: message,
                    session_id: SESSION_ID
                })
            });

            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }

            const data = await response.json();
            removeTypingIndicator();
            addMessage(data.response, 'bot');

        } catch (error) {
            console.error('Chat error:', error);
            removeTypingIndicator();

            // Check if it's a connection error
            if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
                addMessage('Unable to connect to the assistant. Please make sure the server is running and try again.', 'bot');
            } else {
                addMessage('Sorry, I\'m having trouble right now. Please try again in a moment.', 'bot');
            }
        } finally {
            chatInput.disabled = false;
            chatInput.focus();
        }
    }

    // Show typing indicator
    function showTypingIndicator() {
        const indicator = document.createElement('div');
        indicator.className = 'chat-message bot typing-indicator';
        indicator.id = 'typing-indicator';
        indicator.innerHTML = `
            <div class="message-bubble typing-bubble">
                <span class="typing-dot"></span>
                <span class="typing-dot"></span>
                <span class="typing-dot"></span>
            </div>
        `;
        chatMessages.appendChild(indicator);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Remove typing indicator
    function removeTypingIndicator() {
        const indicator = document.getElementById('typing-indicator');
        if (indicator) {
            indicator.remove();
        }
    }

    // Add message to chat
    function addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `chat-message ${sender}`;

        // Escape HTML to prevent XSS
        const escapedText = escapeHtml(text);
        messageDiv.innerHTML = `<div class="message-bubble">${escapedText}</div>`;

        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Escape HTML characters
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // Close chat when clicking outside (optional)
    document.addEventListener('click', (e) => {
        if (chatWindow.classList.contains('active')) {
            if (!chatWindow.contains(e.target) && !chatToggle.contains(e.target)) {
                // Uncomment to enable close on outside click
                // chatWindow.classList.remove('active');
            }
        }
    });

    // Handle Enter key in chat input
    chatInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            chatForm.dispatchEvent(new Event('submit'));
        }
    });
});
