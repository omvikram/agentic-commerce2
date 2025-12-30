# 🤖 Agentic Commerce - AI-Powered Autonomous Shopping

An advanced conversational commerce platform where an AI agent autonomously handles the entire purchase process - from product discovery to payment processing and fulfillment - through natural conversation.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-purple.svg)](https://openai.com/)
[![Stripe](https://img.shields.io/badge/Stripe-API-blueviolet.svg)](https://stripe.com/)

## 🎯 What is Agentic Commerce?

**Agentic Commerce** represents the next evolution in e-commerce, where AI agents don't just assist - they **autonomously execute** the entire shopping journey. The agent:

- 🔍 **Understands intent** through natural conversation
- 💳 **Collects payment info** conversationally (no forms!)
- ✅ **Validates data** in real-time
- 🤖 **Processes payments** autonomously (no "confirm" button)
- 🎁 **Delivers products** instantly (gift card codes)

### Traditional vs Agentic Commerce

| Traditional E-commerce | 🤖 Agentic Commerce |
|------------------------|---------------------|
| Browse catalog pages | Chat: "What do you have?" |
| Fill payment form | Agent: "What's your card number?" |
| Click "Buy Now" | Agent decides when to process |
| Click "Confirm Purchase" | ❌ No confirmation needed |
| Wait for email | ✅ Instant delivery in chat |
| Multiple page redirects | Single conversation |

## ✨ Key Features

### 🎭 Autonomous Agent Behaviors
- **Intent Detection**: Recognizes purchase desire from natural language
- **Conversational Payment**: Collects card details through dialogue
- **Real-time Validation**: Checks card format, expiry, CVC as user types
- **Autonomous Processing**: Automatically completes transaction when ready
- **Instant Fulfillment**: Generates and delivers gift card codes immediately

### 💡 Technical Capabilities
- **ChatGPT Function Calling**: Intelligent function orchestration
- **Session Management**: Tracks conversation state and payment info
- **Stripe Integration**: Secure payment processing with test mode
- **Error Handling**: Graceful recovery from invalid cards or declined payments
- **Gift Card Generation**: Automatic code creation and delivery

### 🎨 User Experience
- **Beautiful Chat UI**: Modern, animated interface
- **Success Modals**: Celebratory purchase confirmations
- **Real-time Feedback**: Typing indicators and smooth transitions
- **Mobile Responsive**: Works on all devices

## 🏗️ Architecture

```
┌─────────────┐
│    User     │
└──────┬──────┘
       │ Natural Language
       ↓
┌─────────────────────────────┐
│   Frontend (index.html)     │
│   - Chat Interface          │
│   - Success Modals          │
│   - Real-time Updates       │
└──────────┬──────────────────┘
           │ HTTP POST /chat
           ↓
┌─────────────────────────────┐
│   Flask Backend (app.py)    │
│   - Conversation Manager    │
│   - Session Storage         │
│   - Function Router         │
└──────────┬──────────────────┘
           │
    ┌──────┴──────┐
    ↓             ↓
┌─────────┐  ┌─────────┐
│ ChatGPT │  │ Stripe  │
│   API   │  │   API   │
└─────────┘  └─────────┘
```

### Data Flow

```
1. User: "I want the $50 gift card"
   ↓
2. ChatGPT: Detects purchase intent
   ↓
3. Agent: "What's your card number?"
   ↓
4. User: "4242424242424242"
   ↓
5. collect_payment_info() → Stores in session
   ↓
6. Agent: "Expiration date?"
   ↓
7. User: "12/2025"
   ↓
8. Agent: "CVC code?"
   ↓
9. User: "123"
   ↓
10. process_autonomous_payment() → Stripe API
    ↓
11. generate_gift_card_code() → Creates code
    ↓
12. Agent: "🎉 Success! Code: ABCD1234EFGH5678"
```

## 📋 Prerequisites

- **Python 3.8+**
- **OpenAI API Account** (with credits)
- **Stripe Account** (test mode)
- **Modern web browser**

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or create project directory
mkdir agentic-commerce
cd agentic-commerce

# Install dependencies
pip install flask openai stripe python-dotenv
```

### 2. Get API Keys

**OpenAI API Key:**
1. Visit [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create new key (starts with `sk-proj-` or `sk-`)
3. Copy and save securely

**Stripe Test Key:**
1. Visit [https://dashboard.stripe.com/test/apikeys](https://dashboard.stripe.com/test/apikeys)
2. Ensure **Test Mode** is ON (top right)
3. Copy **Secret key** (starts with `sk_test_`)

### 3. Configure Environment

Create `.env` file:

```bash
OPENAI_API_KEY=sk-proj-your-openai-api-key-here
STRIPE_SECRET_KEY=sk_test_your-stripe-test-key-here
STRIPE_WEBHOOK_SECRET=whsec_dummy_for_testing
```

### 4. Run Application

```bash
python3 -m venv venv 
source venv/bin/activate 
python3 app.py
```

Expected output:
```
✅ OpenAI API Key loaded
✅ Stripe API Key loaded
✅ Stripe Key: sk_test_51...
✅ Stripe in TEST MODE

🤖 AGENTIC COMMERCE MODE ACTIVATED
Agent will autonomously handle payment collection and processing

* Running on http://127.0.0.1:5000
```

### 5. Open Frontend

Open `index.html` in your browser, or:
```bash
open index.html      # macOS
start index.html     # Windows
xdg-open index.html  # Linux
```

## 💳 Test the Agent

### Example Conversation Flow

```
You: Hi!

Agent: 👋 Hi! I'm your autonomous shopping agent. I can help you 
       purchase gift cards by handling the entire process 
       conversationally. Just tell me what you'd like to buy!

You: What gift cards do you have?

Agent: We have three options:
       • $25 Gift Card - Perfect starter gift
       • $50 Gift Card - Most popular choice  
       • $100 Gift Card - Premium gift option
       Which one would you like?

You: I'll take the $50 one

Agent: Excellent choice! To complete your $50 Gift Card purchase,
       I'll need your payment details. Let's start with your 
       card number (16 digits).

You: 4242424242424242

Agent: Got it! Now, what's the expiration date? Please provide 
       it in MM/YYYY format.

You: 12/2025

Agent: Perfect! And what's the 3-digit CVC code on the back of 
       your card?

You: 123

Agent: [Automatically processes payment]
       🎉 Payment successful! Your $50 Gift Card has been 
       purchased and activated.
       
       Gift Card Code: XNFK8H2M9PL4QR5T
       Payment ID: pi_3AbC123xYz
       Amount: $50.00 USD
       
       Your gift card is ready to use!

[Success modal appears with gift card details]
```

### Test Cards

| Card Number | Expected Result |
|-------------|----------------|
| `4242424242424242` | ✅ Payment succeeds |
| `4000000000000002` | ❌ Card declined |
| `4000000000009995` | ❌ Insufficient funds |
| `4000002500003155` | 🔐 Requires 3D Secure |

**Other Details:**
- **Expiry:** Any future date (e.g., `12/2025`, `06/2027`)
- **CVC:** Any 3 digits (e.g., `123`, `456`)
- **Email:** Optional (e.g., `test@example.com`)

More test cards: [Stripe Testing Docs](https://stripe.com/docs/testing#cards)

## 📁 Project Structure

```
agentic-commerce/
├── app.py                 # Flask backend with agentic logic
├── index.html            # Frontend chat interface
├── .env                  # Environment variables (create this)
├── .gitignore           # Git ignore file
├── README.md            # This file
├── DEMO_GUIDE.md        # Detailed demo scenarios
└── requirements.txt     # Python dependencies
```

## 🔧 Configuration

### Product Catalog

Edit products in `app.py`:

```python
PRODUCTS = {
    "gift_card_25": {
        "name": "$25 Gift Card",
        "price": 2500,  # Amount in cents
        "currency": "usd",
        "description": "Perfect starter gift"
    },
    "gift_card_50": {
        "name": "$50 Gift Card",
        "price": 5000,
        "currency": "usd",
        "description": "Most popular choice"
    },
    # Add more products...
}
```

### Agent Behavior

Customize the system prompt in `app.py`:

```python
{
    "role": "system",
    "content": """You are an autonomous AI shopping agent..."""
}
```

### UI Customization

Edit colors in `index.html`:

```css
/* Main gradient */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

## 🔌 API Reference

### POST /chat

Process user messages and execute agent functions.

**Request:**
```json
{
  "message": "I want to buy a gift card",
  "session_id": "user_session_123"
}
```

**Response (Normal):**
```json
{
  "response": "Great! Which gift card would you like?",
  "session_id": "user_session_123"
}
```

**Response (With Gift Card):**
```json
{
  "response": "🎉 Payment successful! Your gift card code is...",
  "session_id": "user_session_123",
  "gift_card_data": {
    "success": true,
    "payment_id": "pi_3AbC123xYz",
    "amount": 50.00,
    "currency": "USD",
    "product_name": "$50 Gift Card",
    "gift_card_code": "XNFK8H2M9PL4QR5T",
    "status": "succeeded"
  }
}
```

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "mode": "agentic_commerce"
}
```

### POST /webhook

Stripe webhook handler (for payment confirmations).

## 🔐 Security

### Current Setup (Development)
✅ Test mode only - no real charges  
✅ API keys in `.env` file  
✅ CORS enabled for local testing  
✅ Test cards only  

### Production Considerations
⚠️ **Never deploy this exact code to production**

**Required for Production:**
- [ ] Use Stripe Elements (tokenization)
- [ ] PCI DSS compliance
- [ ] HTTPS everywhere
- [ ] User authentication
- [ ] Rate limiting
- [ ] Input sanitization
- [ ] CSRF protection
- [ ] Webhook signature verification
- [ ] Database for persistence
- [ ] Encrypted storage
- [ ] Audit logging
- [ ] Fraud detection
- [ ] KYC/AML compliance

## 🧪 Testing & Development

### Run Tests

```bash
# Test health endpoint
curl http://localhost:5000/health

# Test chat endpoint
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What gift cards do you have?",
    "session_id": "test_123"
  }'
```

### Debug Mode

The Flask app runs in debug mode by default:
```python
app.run(debug=True, port=5000)
```

### View Logs

- **Backend logs:** Check terminal running Flask
- **Frontend logs:** Browser console (F12 → Console)
- **Stripe logs:** [Dashboard → Logs](https://dashboard.stripe.com/test/logs)

## 📊 Monitoring

### Stripe Dashboard

View test payments:
- [Payments](https://dashboard.stripe.com/test/payments)
- [Customers](https://dashboard.stripe.com/test/customers)
- [Logs](https://dashboard.stripe.com/test/logs)

### Session Management

Payment sessions are stored in-memory:
```python
payment_sessions = {
    "session_id": {
        "product_id": "gift_card_50",
        "card_number": "424242******4242",
        "status": "completed",
        "gift_card_code": "ABCD1234EFGH5678"
    }
}
```

**Note:** Sessions reset when server restarts.

## 🚧 Roadmap

### Phase 1: Current (✅ Complete)
- [x] Conversational payment collection
- [x] Autonomous payment processing
- [x] Gift card generation
- [x] Success modals
- [x] Test card support

### Phase 2: Enhanced Features
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] User authentication & profiles
- [ ] Email delivery of gift cards
- [ ] Order history
- [ ] Multiple payment methods
- [ ] Subscription products

### Phase 3: Production Ready
- [ ] Stripe Elements integration
- [ ] Production deployment (Heroku/AWS)
- [ ] Webhook verification
- [ ] Real payment processing
- [ ] Admin dashboard
- [ ] Analytics & reporting

### Phase 4: Advanced
- [ ] Voice interface (speech-to-text)
- [ ] Multi-language support
- [ ] Recommendation engine
- [ ] Loyalty program
- [ ] Refund processing
- [ ] Fraud detection

## 🐛 Troubleshooting

### Common Issues

**"API key not found" Error**
```bash
# Check .env file exists
ls -la .env

# Verify content (no spaces around =)
cat .env

# Restart Flask server
python app.py
```

**"Model not found" Error**
```python
# Update to available model
model="gpt-4o-mini"  # or "gpt-3.5-turbo"
```

**"Card declined" in Test Mode**
- Verify using test card: `4242424242424242`
- Check Stripe is in **Test Mode**
- Ensure Stripe key starts with `sk_test_`

**Agent doesn't collect payment info**
- Check terminal for function call logs
- Verify OpenAI API has credits
- Try rephrasing: "I want to buy the $50 card"

**Success modal doesn't show**
- Check browser console (F12) for errors
- Verify `gift_card_data` in API response
- Clear browser cache

### Getting Help

1. Check the [DEMO_GUIDE.md](DEMO_GUIDE.md) for detailed scenarios
2. Review [Stripe Testing Docs](https://stripe.com/docs/testing)
3. Check [OpenAI Function Calling Docs](https://platform.openai.com/docs/guides/function-calling)
4. Open browser console for JavaScript errors
5. Check Flask terminal for backend errors

## 📚 Documentation & Resources

### Official Documentation
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Stripe API Reference](https://stripe.com/docs/api)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Stripe Testing Guide](https://stripe.com/docs/testing)

### Related Concepts
- **Agentic AI**: Autonomous decision-making systems
- **Function Calling**: LLM tool usage patterns
- **Conversational Commerce**: Chat-based shopping
- **Payment Tokenization**: Secure card handling

## 🤝 Contributing

We welcome contributions! Here's how:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Add comments for complex logic
- Test with multiple scenarios
- Update README for new features

## 📄 License

MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## 🙏 Acknowledgments

- **OpenAI** for ChatGPT and function calling capabilities
- **Stripe** for payment processing infrastructure
- **Flask** for the lightweight web framework
- The **open-source community** for inspiration and tools

## 👨‍💻 Author

Built with ❤️ to demonstrate the future of conversational commerce

- **GitHub:** [Your GitHub]
- **LinkedIn:** [Your LinkedIn]
- **Twitter:** [Your Twitter]

## 📞 Support

For questions or issues:
- 📧 Email: your.email@example.com
- 💬 GitHub Issues: [Create an issue]
- 🐦 Twitter: @yourhandle

## ⭐ Show Your Support

If you find this project useful, please give it a ⭐ on GitHub!

---

**🤖 Welcome to the future of commerce - where AI agents handle everything conversationally!**

**Status:** Demo / Educational / Portfolio Project  
**Mode:** Agentic Commerce (Autonomous Agent)  
**Environment:** Test Mode (Safe to experiment)

**Ready to see AI commerce in action? Start the server and say "I want to buy a gift card"!** 🚀