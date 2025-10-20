// DOM Elements
const chatMessages = document.getElementById('chatMessages');
const chatForm = document.getElementById('chatForm');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const clearBtn = document.getElementById('clearBtn');
const typingIndicator = document.getElementById('typingIndicator');
const topicButtons = document.querySelectorAll('.topic-btn');

// Event Listeners
chatForm.addEventListener('submit', handleSubmit);
clearBtn.addEventListener('click', clearConversation);

topicButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const topic = btn.getAttribute('data-topic');
        userInput.value = topic;
        handleSubmit(new Event('submit'));
    });
});

// Handle form submission
async function handleSubmit(e) {
    e.preventDefault();

    const message = userInput.value.trim();
    if (!message) return;

    // Add user message to chat
    addMessage(message, 'user');

    // Clear input
    userInput.value = '';

    // Disable send button and show typing indicator
    sendBtn.disabled = true;
    typingIndicator.style.display = 'flex';

    try {
        // Send message to backend
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        // Simulate typing delay for better UX
        await new Promise(resolve => setTimeout(resolve, 500));

        // Hide typing indicator
        typingIndicator.style.display = 'none';

        if (response.ok) {
            // Add bot response to chat
            addMessage(data.response, 'bot');
        } else {
            addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        }
    } catch (error) {
        console.error('Error:', error);
        typingIndicator.style.display = 'none';
        addMessage('Sorry, I could not connect to the server. Please try again.', 'bot');
    } finally {
        // Re-enable send button
        sendBtn.disabled = false;
        userInput.focus();
    }
}

// Add message to chat
function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    // Convert markdown-style formatting to HTML
    let formattedText = text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');

    // Handle bullet points
    if (formattedText.includes('•') || formattedText.includes('-')) {
        const lines = formattedText.split('<br>');
        let inList = false;
        let processedLines = [];

        lines.forEach(line => {
            const trimmedLine = line.trim();
            if (trimmedLine.startsWith('•') || trimmedLine.startsWith('-')) {
                if (!inList) {
                    processedLines.push('<ul>');
                    inList = true;
                }
                const listItem = trimmedLine.substring(1).trim();
                processedLines.push(`<li>${listItem}</li>`);
            } else {
                if (inList && trimmedLine) {
                    processedLines.push('</ul>');
                    inList = false;
                }
                if (trimmedLine) {
                    processedLines.push(trimmedLine);
                }
            }
        });

        if (inList) {
            processedLines.push('</ul>');
        }

        formattedText = processedLines.join('<br>');
    }

    contentDiv.innerHTML = formattedText;
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);

    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Clear conversation
async function clearConversation() {
    if (confirm('Are you sure you want to clear the conversation?')) {
        try {
            await fetch('/api/clear', {
                method: 'POST'
            });

            // Clear chat messages except welcome message
            chatMessages.innerHTML = `
                <div class="message bot-message">
                    <div class="message-content">
                        <strong>Welcome to the Investor Knowledge Chatbot!</strong><br><br>
                        I'm here to help you learn about stock portfolio investments. You can:
                        <ul>
                            <li>Click on any quick topic on the left</li>
                            <li>Type your own questions below</li>
                            <li>Ask about stocks, portfolios, risk management, analysis, and more</li>
                        </ul>
                        What would you like to learn about today?
                    </div>
                </div>
            `;
        } catch (error) {
            console.error('Error clearing conversation:', error);
            alert('Failed to clear conversation. Please try again.');
        }
    }
}

// Focus input on load
window.addEventListener('load', () => {
    userInput.focus();
});

// Handle Enter key in input
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        handleSubmit(e);
    }
});
