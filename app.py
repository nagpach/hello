from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

class InvestorChatbot:
    """Investor Chatbot with stock portfolio investment knowledge"""

    def __init__(self):
        self.knowledge_base = self._load_knowledge_base()
        self.conversation_history = []

    def _load_knowledge_base(self):
        """Load investor knowledge base"""
        return {
            "stock_basics": {
                "keywords": ["stock", "share", "equity", "what is"],
                "response": """Stocks (or shares) represent ownership in a company. When you buy a stock, you become a partial owner of that company. Stocks can provide returns through:
• Capital appreciation (price increases)
• Dividends (company profit distributions)
• Voting rights in company decisions

Key concepts to understand:
- Market capitalization: Total value of all shares
- P/E ratio: Price-to-earnings ratio (valuation metric)
- Dividend yield: Annual dividends per share / stock price"""
            },
            "portfolio_diversification": {
                "keywords": ["diversif", "portfolio allocation", "spread risk", "asset allocation"],
                "response": """Diversification is crucial for managing investment risk. Here's a smart approach:

1. **Asset Allocation**:
   - Stocks: 60-80% (growth potential)
   - Bonds: 15-30% (stability)
   - Cash/Alternatives: 5-10% (liquidity)

2. **Sector Diversification**:
   - Technology, Healthcare, Finance, Consumer Goods
   - Avoid over-concentration in one sector

3. **Geographic Diversification**:
   - Domestic and international stocks
   - Emerging and developed markets

4. **Company Size Mix**:
   - Large-cap (stability)
   - Mid-cap (balanced)
   - Small-cap (growth potential)

Rule of thumb: Don't put more than 5-10% in any single stock."""
            },
            "risk_management": {
                "keywords": ["risk", "loss", "protect", "stop loss", "volatility"],
                "response": """Risk management is essential for long-term success:

**Key Strategies**:
1. **Stop-Loss Orders**: Automatically sell if price drops to a certain level
2. **Position Sizing**: Never risk more than 2-3% of portfolio on one trade
3. **Risk-Reward Ratio**: Aim for at least 1:2 (risk $1 to potentially gain $2)
4. **Time Horizon**: Match investments to your timeline
   - Short-term (< 3 years): Lower risk assets
   - Long-term (> 5 years): Can handle more volatility

**Risk Tolerance Assessment**:
- Conservative: 30% stocks, 70% bonds
- Moderate: 60% stocks, 40% bonds
- Aggressive: 80% stocks, 20% bonds"""
            },
            "fundamental_analysis": {
                "keywords": ["fundamental", "analysis", "value", "financial statement", "earnings"],
                "response": """Fundamental analysis evaluates a company's intrinsic value:

**Key Metrics to Analyze**:

1. **Profitability**:
   - EPS (Earnings Per Share): Net income / shares outstanding
   - ROE (Return on Equity): Net income / shareholder equity
   - Profit Margins: Net income / revenue

2. **Valuation**:
   - P/E Ratio: Stock price / earnings per share
   - P/B Ratio: Market price / book value
   - PEG Ratio: P/E / earnings growth rate

3. **Financial Health**:
   - Debt-to-Equity: Total debt / shareholder equity
   - Current Ratio: Current assets / current liabilities
   - Free Cash Flow: Operating cash - capital expenditures

4. **Growth**:
   - Revenue growth (year-over-year)
   - Earnings growth
   - Market share trends"""
            },
            "technical_analysis": {
                "keywords": ["technical", "chart", "trend", "indicator", "moving average"],
                "response": """Technical analysis uses price patterns and indicators:

**Popular Indicators**:

1. **Moving Averages**:
   - SMA (Simple Moving Average): Average price over time
   - EMA (Exponential Moving Average): Weighted toward recent prices
   - Crossover strategy: Buy when short MA crosses above long MA

2. **Momentum Indicators**:
   - RSI (Relative Strength Index): Overbought (>70) or oversold (<30)
   - MACD: Trend following momentum indicator
   - Stochastic Oscillator: Momentum indicator comparing closing price to range

3. **Volume Analysis**:
   - High volume + price increase = strong trend
   - Low volume + price increase = weak trend

4. **Support & Resistance**:
   - Support: Price level where buying interest is strong
   - Resistance: Price level where selling pressure increases

**Tip**: Combine technical analysis with fundamental analysis for better decisions."""
            },
            "dividend_investing": {
                "keywords": ["dividend", "passive income", "dividend yield", "payout"],
                "response": """Dividend investing creates passive income streams:

**Key Concepts**:

1. **Dividend Yield**: Annual dividend / stock price
   - Example: $4 dividend, $100 stock = 4% yield
   - Good yield: 2-6% (varies by sector)

2. **Dividend Payout Ratio**: Dividends / net income
   - Sustainable: 35-55%
   - Too high (>70%): May be unsustainable

3. **Dividend Growth Rate**: Annual increase in dividend payments
   - Dividend aristocrats: 25+ years of increases

**Building a Dividend Portfolio**:
1. Focus on established companies (blue chips)
2. Look for consistent payment history
3. Diversify across sectors
4. Reinvest dividends (DRIP) for compound growth
5. Monitor payout sustainability

**Benefits**:
- Regular income
- Lower volatility
- Compound growth potential"""
            },
            "market_timing": {
                "keywords": ["when to buy", "when to sell", "market timing", "entry point", "exit"],
                "response": """Market timing is challenging, but here are practical guidelines:

**Buying Strategy**:
1. **Dollar-Cost Averaging**: Invest fixed amounts regularly
   - Reduces impact of volatility
   - Removes emotion from timing

2. **Buy the Dip**: Purchase during market corrections
   - Look for 10-20% pullbacks in quality stocks
   - Have cash reserves ready

3. **Value Opportunities**:
   - P/E ratio below historical average
   - Positive news but temporary price drop

**Selling Strategy**:
1. **Profit Taking**: Sell portion when targets hit
2. **Rebalancing**: Maintain target allocation
3. **Cut Losses**: Exit if thesis changes
4. **Overvaluation**: P/E significantly above average

**Important**: Time IN the market beats timing THE market. Focus on long-term investing rather than short-term trading."""
            },
            "etf_investing": {
                "keywords": ["etf", "index fund", "passive", "s&p 500", "mutual fund"],
                "response": """ETFs (Exchange-Traded Funds) offer diversified, low-cost investing:

**Advantages**:
1. **Instant Diversification**: Own hundreds of stocks with one purchase
2. **Low Fees**: Expense ratios typically 0.03-0.20%
3. **Liquidity**: Trade like stocks during market hours
4. **Transparency**: Holdings disclosed daily

**Popular ETF Types**:

1. **Broad Market**:
   - S&P 500 ETFs (VOO, SPY, IVV)
   - Total Market ETFs (VTI, ITOT)

2. **Sector ETFs**:
   - Technology (XLK, VGT)
   - Healthcare (XLV, VHT)
   - Financial (XLF, VFH)

3. **International**:
   - Developed Markets (VEA, IEFA)
   - Emerging Markets (VWO, IEMG)

4. **Bond ETFs**:
   - Government Bonds (TLT, IEF)
   - Corporate Bonds (LQD, VCIT)

**Core Portfolio Strategy**:
- 70% broad market ETF (S&P 500)
- 20% international ETF
- 10% bond ETF"""
            },
            "tax_strategy": {
                "keywords": ["tax", "capital gains", "tax-efficient", "ira", "401k", "roth"],
                "response": """Tax-efficient investing maximizes your returns:

**Tax-Advantaged Accounts**:

1. **401(k)**:
   - Pre-tax contributions
   - Employer matching (free money!)
   - Limit: $23,000/year (2024)

2. **Traditional IRA**:
   - Tax-deductible contributions
   - Tax-deferred growth
   - Limit: $7,000/year (2024)

3. **Roth IRA**:
   - After-tax contributions
   - Tax-free growth and withdrawals
   - Best for younger investors

**Capital Gains Tax**:
- Short-term (<1 year): Taxed as ordinary income
- Long-term (>1 year): 0%, 15%, or 20% based on income
- Strategy: Hold stocks >1 year when possible

**Tax-Loss Harvesting**:
- Sell losing positions to offset gains
- Can deduct up to $3,000 against income
- Avoid wash sale rule (don't rebuy within 30 days)

**Account Location Strategy**:
- Tax-advantaged accounts: Bonds, REITs, high-dividend stocks
- Taxable accounts: Growth stocks, index funds"""
            },
            "beginner_start": {
                "keywords": ["beginner", "start", "how do i", "new to", "first time"],
                "response": """Welcome to investing! Here's your step-by-step starter guide:

**Step 1: Build Your Foundation**
1. Emergency fund: 3-6 months of expenses in savings
2. Pay off high-interest debt (credit cards)
3. Understand your risk tolerance

**Step 2: Choose Your Accounts**
1. Start with employer 401(k) for matching
2. Open a Roth IRA (if eligible)
3. Consider a brokerage account (Fidelity, Vanguard, Schwab)

**Step 3: Your First Investments**
For beginners, start simple:
- S&P 500 index fund (VOO, SPY)
- Total market index fund (VTI)
- Target-date retirement fund

**Step 4: Investment Strategy**
1. Start with $100-500/month (whatever you can afford)
2. Use dollar-cost averaging (invest regularly)
3. Reinvest dividends automatically
4. Don't check daily - invest for long term!

**Step 5: Learn & Grow**
- Read: "The Intelligent Investor" by Benjamin Graham
- Follow: Reputable financial websites
- Avoid: Get-rich-quick schemes and hot tips

**First Year Goal**: Invest consistently, learn basics, resist urge to trade frequently."""
            },
            "common_mistakes": {
                "keywords": ["mistake", "avoid", "error", "wrong", "pitfall"],
                "response": """Avoid these common investor mistakes:

**1. Emotional Trading**
❌ Selling in panic during market drops
❌ Buying hype stocks at peaks
✅ Stick to your strategy regardless of emotions

**2. Lack of Diversification**
❌ Putting all money in one stock
❌ Over-concentration in one sector
✅ Spread across 15-20+ different investments

**3. Timing the Market**
❌ Trying to predict market tops/bottoms
❌ Waiting for "perfect" entry point
✅ Dollar-cost average consistently

**4. Ignoring Fees**
❌ High expense ratio funds (>1%)
❌ Excessive trading commissions
✅ Use low-cost index funds (<0.20%)

**5. Following Hot Tips**
❌ Buying based on social media hype
❌ Acting on "insider" information
✅ Do your own research

**6. Not Having a Plan**
❌ Investing without goals
❌ No exit strategy
✅ Define timeline, goals, risk tolerance

**7. Overtrading**
❌ Constantly buying/selling
❌ Chasing short-term gains
✅ Buy quality, hold long-term

**8. Ignoring Tax Implications**
❌ Not utilizing tax-advantaged accounts
❌ Taking unnecessary short-term gains
✅ Be tax-efficient

Remember: Slow and steady wins the race!"""
            }
        }

    def get_response(self, user_message):
        """Generate response based on user message"""
        user_message_lower = user_message.lower()

        # Check for greetings
        greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
        if any(greeting in user_message_lower for greeting in greetings):
            return """Hello! Welcome to the Investor Knowledge Chatbot. 👋

I'm here to help you learn about stock portfolio investments. I can assist you with:

• Stock basics and investing fundamentals
• Portfolio diversification strategies
• Risk management techniques
• Fundamental and technical analysis
• Dividend investing strategies
• ETF and index fund investing
• Tax-efficient investing
• Beginner guidance and common mistakes to avoid

What would you like to learn about today?"""

        # Check for help requests
        if "help" in user_message_lower or "can you do" in user_message_lower:
            return """I can help you with various investment topics:

📊 **Investment Basics**: Stocks, shares, equity fundamentals
📈 **Portfolio Management**: Diversification and asset allocation
⚠️ **Risk Management**: Stop-loss, position sizing, volatility
🔍 **Analysis Methods**: Fundamental and technical analysis
💰 **Income Investing**: Dividend strategies and passive income
📉 **Trading Strategy**: Market timing, entry/exit points
🎯 **ETF Investing**: Index funds and passive strategies
💳 **Tax Strategy**: Tax-efficient investing and retirement accounts
🌱 **Beginner Guide**: Getting started with investing
⚡ **Avoid Mistakes**: Common pitfalls and how to avoid them

Just ask me a question about any of these topics!"""

        # Search knowledge base
        best_match = None
        highest_score = 0

        for topic, content in self.knowledge_base.items():
            score = sum(1 for keyword in content["keywords"] if keyword in user_message_lower)
            if score > highest_score:
                highest_score = score
                best_match = content

        if best_match and highest_score > 0:
            return best_match["response"]

        # Default response with suggestions
        return """I'm not sure I understand your question completely. Let me help you with some popular topics:

**Popular Questions**:
• "What are stocks and how do they work?"
• "How should I diversify my portfolio?"
• "How do I manage investment risk?"
• "What is fundamental analysis?"
• "How do I analyze charts?" (technical analysis)
• "Tell me about dividend investing"
• "When should I buy or sell stocks?"
• "What are ETFs?"
• "How can I invest tax-efficiently?"
• "I'm a beginner, how do I start?"
• "What mistakes should I avoid?"

Try asking about any of these topics, or rephrase your question!"""

# Initialize chatbot
chatbot = InvestorChatbot()

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')

        if not user_message:
            return jsonify({'error': 'No message provided'}), 400

        # Get chatbot response
        response = chatbot.get_response(user_message)

        # Store in conversation history
        chatbot.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user': user_message,
            'bot': response
        })

        return jsonify({
            'response': response,
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    return jsonify({'history': chatbot.conversation_history})

@app.route('/api/clear', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    chatbot.conversation_history = []
    return jsonify({'message': 'History cleared'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
