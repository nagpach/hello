# Investor Knowledge Chatbot

A comprehensive AI-powered chatbot application designed to help investors learn about stock portfolio investments, risk management, and various investment strategies.

## Features

- **Interactive Chat Interface**: Beautiful, modern UI with real-time messaging
- **Comprehensive Knowledge Base**: Covers 11+ investment topics including:
  - Stock basics and fundamentals
  - Portfolio diversification strategies
  - Risk management techniques
  - Fundamental and technical analysis
  - Dividend investing
  - ETF and index fund investing
  - Tax-efficient investing strategies
  - Beginner guidance
  - Common investing mistakes to avoid

- **Quick Topic Access**: Pre-configured buttons for instant access to popular topics
- **Conversation History**: Track your learning journey
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Real-time Responses**: Fast and informative answers to investment questions

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **API**: RESTful endpoints
- **Styling**: Modern gradient design with animations

## Project Structure

```
hello/
├── app.py                      # Flask backend application
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css          # Styling and animations
│   └── js/
│       └── script.js          # Frontend logic and API calls
└── README.md                  # This file
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd hello
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

### Starting a Conversation

1. Open your web browser and navigate to `http://localhost:5000`
2. You'll see a welcome message from the chatbot
3. Either:
   - Click on any quick topic button on the left sidebar
   - Type your own question in the input field at the bottom
   - Press Enter or click the Send button

### Example Questions

- "What are stocks and how do they work?"
- "How should I diversify my portfolio?"
- "Tell me about dividend investing"
- "What is fundamental analysis?"
- "I'm a beginner, how do I start investing?"
- "What mistakes should I avoid?"

### Available Topics

1. **Stock Basics**: Understanding stocks, shares, and equity fundamentals
2. **Portfolio Diversification**: Asset allocation and spreading risk
3. **Risk Management**: Stop-loss orders, position sizing, and volatility management
4. **Fundamental Analysis**: Evaluating company financials and intrinsic value
5. **Technical Analysis**: Chart patterns, indicators, and trend analysis
6. **Dividend Investing**: Passive income strategies and dividend growth
7. **Market Timing**: When to buy and sell stocks
8. **ETF Investing**: Index funds and passive investment strategies
9. **Tax Strategy**: Tax-efficient investing and retirement accounts
10. **Beginner Guide**: Step-by-step guide for new investors
11. **Common Mistakes**: Pitfalls to avoid in investing

## API Endpoints

### POST /api/chat

Send a message to the chatbot.

**Request Body:**
```json
{
  "message": "What are stocks?"
}
```

**Response:**
```json
{
  "response": "Stocks (or shares) represent ownership in a company...",
  "timestamp": "2024-10-20T12:34:56.789"
}
```

### GET /api/history

Retrieve conversation history.

**Response:**
```json
{
  "history": [
    {
      "timestamp": "2024-10-20T12:34:56.789",
      "user": "What are stocks?",
      "bot": "Stocks represent ownership..."
    }
  ]
}
```

### POST /api/clear

Clear conversation history.

**Response:**
```json
{
  "message": "History cleared"
}
```

## Features Explained

### Chatbot Intelligence

The chatbot uses keyword matching to understand user intent and provides detailed, educational responses. It covers:

- Investment fundamentals
- Practical strategies
- Real-world examples
- Risk management tips
- Actionable advice

### Responsive Design

The application automatically adapts to different screen sizes:
- Desktop: Full sidebar with chat interface
- Mobile: Collapsible topic list with optimized layout

### User Experience

- Smooth animations and transitions
- Typing indicators during processing
- Auto-scroll to latest messages
- Clear conversation history option
- Keyboard shortcuts (Enter to send)

## Customization

### Adding New Topics

Edit `app.py` and add new entries to the `knowledge_base` dictionary in the `InvestorChatbot` class:

```python
"new_topic": {
    "keywords": ["keyword1", "keyword2"],
    "response": "Your detailed response here..."
}
```

### Styling Changes

Modify `static/css/style.css` to customize colors, fonts, and layout.

### Frontend Behavior

Edit `static/js/script.js` to modify chat behavior and API interactions.

## Deployment

### Local Development

```bash
python app.py
```

### Production Deployment

For production, consider:

1. **Using a production WSGI server** (Gunicorn, uWSGI):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Setting up environment variables**:
   - Remove `debug=True` from `app.run()`
   - Use environment-based configuration

3. **Adding HTTPS**:
   - Use a reverse proxy (Nginx, Apache)
   - Obtain SSL certificates (Let's Encrypt)

4. **Cloud Platforms**:
   - Deploy to Heroku, AWS, Google Cloud, or Azure
   - Use managed services for scalability

## Security Considerations

- Input validation on all API endpoints
- CORS configured for cross-origin requests
- No sensitive data storage (stateless conversations)
- Rate limiting recommended for production

## Future Enhancements

Potential improvements:
- Integration with real-time stock market APIs
- User authentication and saved conversations
- Personalized portfolio recommendations
- Machine learning-based response generation
- Multi-language support
- Voice input/output capabilities
- Chart and graph visualizations
- News feed integration

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is open-source and available under the MIT License.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact the development team

## Disclaimer

This chatbot provides educational information only and should not be considered as financial advice. Always consult with a qualified financial advisor before making investment decisions.

---

**Built with Flask, HTML, CSS, and JavaScript**

Happy Investing!
