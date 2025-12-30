from flask import Flask, request, jsonify
import openai
import stripe
import json
import os
import re
import random
import string
from typing import List, Dict
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Add CORS headers manually
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    response.headers.add('Access-Control-Allow-Methods', 'GET,POST,OPTIONS')
    return response

# Configuration - Initialize OpenAI client
client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
STRIPE_WEBHOOK_SECRET = os.getenv('STRIPE_WEBHOOK_SECRET')

# In-memory conversation history and payment sessions
conversations = {}
payment_sessions = {}  # Tracks payment info collection

# Sample product catalog
PRODUCTS = {
    "gift_card_25": {
        "name": "$25 Gift Card",
        "price": 2500,
        "currency": "usd",
        "description": "Perfect starter gift"
    },
    "gift_card_50": {
        "name": "$50 Gift Card",
        "price": 5000,
        "currency": "usd",
        "description": "Most popular choice"
    },
    "gift_card_100": {
        "name": "$100 Gift Card",
        "price": 10000,
        "currency": "usd",
        "description": "Premium gift option"
    }
}

# Define available functions for ChatGPT
tools = [
    {
        "type": "function",
        "function": {
            "name": "list_products",
            "description": "Get list of available products for sale",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "collect_payment_info",
            "description": "Store customer payment information collected through conversation",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_id": {
                        "type": "string",
                        "description": "The product ID to purchase"
                    },
                    "card_number": {
                        "type": "string",
                        "description": "Credit card number (16 digits, no spaces)"
                    },
                    "exp_month": {
                        "type": "integer",
                        "description": "Expiration month (1-12)"
                    },
                    "exp_year": {
                        "type": "integer",
                        "description": "Expiration year (4 digits, e.g., 2025)"
                    },
                    "cvc": {
                        "type": "string",
                        "description": "Card security code (3 digits)"
                    },
                    "email": {
                        "type": "string",
                        "description": "Customer email address"
                    }
                },
                "required": ["product_id", "card_number", "exp_month", "exp_year", "cvc"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "process_autonomous_payment",
            "description": "Process payment autonomously using collected payment information",
            "parameters": {
                "type": "object",
                "properties": {
                    "session_id": {
                        "type": "string",
                        "description": "The session ID containing payment info"
                    }
                },
                "required": ["session_id"]
            }
        }
    }
]

def list_products() -> str:
    """Return list of available products"""
    products_info = []
    for pid, product in PRODUCTS.items():
        products_info.append({
            "id": pid,
            "name": product["name"],
            "price": f"${product['price']/100:.2f}",
            "description": product["description"]
        })
    return json.dumps(products_info)

def generate_gift_card_code():
    """Generate a random gift card code"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))

def validate_card_number(card_number: str) -> bool:
    """Basic validation for card number"""
    # Remove spaces and dashes
    card_number = re.sub(r'[\s-]', '', card_number)
    return len(card_number) == 16 and card_number.isdigit()

def collect_payment_info(session_id: str, product_id: str, card_number: str, 
                        exp_month: int, exp_year: int, cvc: str, email: str = None) -> str:
    """Store payment information for autonomous processing"""
    
    if product_id not in PRODUCTS:
        return json.dumps({"error": "Product not found"})
    
    # Validate inputs
    if not validate_card_number(card_number):
        return json.dumps({"error": "Invalid card number format"})
    
    if not (1 <= exp_month <= 12):
        return json.dumps({"error": "Invalid expiration month"})
    
    if exp_year < 2024:
        return json.dumps({"error": "Card has expired"})
    
    if not (len(cvc) == 3 and cvc.isdigit()):
        return json.dumps({"error": "Invalid CVC"})
    
    # Store payment info in session
    payment_sessions[session_id] = {
        "product_id": product_id,
        "card_number": re.sub(r'[\s-]', '', card_number),
        "exp_month": exp_month,
        "exp_year": exp_year,
        "cvc": cvc,
        "email": email,
        "status": "collected"
    }
    
    print(f"✅ Payment info collected for session: {session_id}")
    
    return json.dumps({
        "success": True,
        "message": "Payment information collected successfully",
        "ready_to_process": True,
        "product": PRODUCTS[product_id]["name"]
    })

def process_autonomous_payment(session_id: str) -> str:
    """Process payment autonomously using stored payment info"""
    
    if session_id not in payment_sessions:
        return json.dumps({"error": "No payment information found. Please provide payment details first."})
    
    payment_info = payment_sessions[session_id]
    product = PRODUCTS[payment_info["product_id"]]
    
    try:
        print(f"🤖 Agent processing autonomous payment for session: {session_id}")
        
        # Use Stripe test tokens instead of raw card data
        # Map common test cards to their tokens
        card_to_token = {
            '4242424242424242': 'pm_card_visa',
            '4000056655665556': 'pm_card_visa_debit',
            '5555555555554444': 'pm_card_mastercard',
            '2223003122003222': 'pm_card_mastercard',
            '4000002500003155': 'pm_card_authenticationRequired',
            '4000000000009995': 'pm_card_chargeDeclinedInsufficientFunds',
            '4000000000000002': 'pm_card_chargeDeclined',
        }
        
        # Check if it's a known test card
        card_number = payment_info['card_number']
        
        if card_number in card_to_token:
            # Use test token
            payment_method_id = card_to_token[card_number]
            print(f"✅ Using test token: {payment_method_id}")
        else:
            # Create a token for testing (works for test cards)
            try:
                token = stripe.Token.create(
                    card={
                        'number': card_number,
                        'exp_month': payment_info['exp_month'],
                        'exp_year': payment_info['exp_year'],
                        'cvc': payment_info['cvc'],
                    }
                )
                
                # Create payment method from token
                payment_method = stripe.PaymentMethod.create(
                    type='card',
                    card={'token': token.id}
                )
                payment_method_id = payment_method.id
                print(f"✅ Payment method created: {payment_method_id}")
                
            except stripe.error.CardError as e:
                return json.dumps({
                    "error": True,
                    "message": f"Card error: {e.user_message or 'Invalid card details'}"
                })
        
        # Create and confirm payment intent
        payment_intent = stripe.PaymentIntent.create(
            amount=product['price'],
            currency=product['currency'],
            payment_method=payment_method_id,
            confirm=True,
            automatic_payment_methods={
                'enabled': True,
                'allow_redirects': 'never'
            },
            receipt_email=payment_info.get('email'),
            metadata={
                'product_id': payment_info['product_id'],
                'product_name': product['name'],
                'session_id': session_id
            }
        )
        
        print(f"✅ Payment Intent: {payment_intent.id} - Status: {payment_intent.status}")
        
        if payment_intent.status == 'succeeded':
            # Generate gift card code
            gift_card_code = generate_gift_card_code()
            
            # Update session with success
            payment_sessions[session_id]["status"] = "completed"
            payment_sessions[session_id]["payment_id"] = payment_intent.id
            payment_sessions[session_id]["gift_card_code"] = gift_card_code
            
            return json.dumps({
                "success": True,
                "payment_id": payment_intent.id,
                "amount": payment_intent.amount / 100,
                "currency": payment_intent.currency.upper(),
                "status": "succeeded",
                "product_name": product['name'],
                "gift_card_code": gift_card_code,
                "message": f"🎉 Payment successful! Your {product['name']} gift card code is: {gift_card_code}"
            })
        else:
            return json.dumps({
                "success": False,
                "status": payment_intent.status,
                "message": "Payment requires additional action"
            })
            
    except stripe.error.CardError as e:
        print(f"❌ Card Error: {str(e)}")
        return json.dumps({
            "error": True,
            "message": f"Card declined: {e.user_message or str(e)}"
        })
    except stripe.error.StripeError as e:
        print(f"❌ Stripe Error: {str(e)}")
        return json.dumps({
            "error": True,
            "message": f"Payment error: {str(e)}"
        })
    except Exception as e:
        print(f"❌ General Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return json.dumps({
            "error": True,
            "message": str(e)
        })

def execute_function(function_name: str, arguments: Dict, session_id: str = None) -> str:
    """Execute the requested function"""
    if function_name == "list_products":
        return list_products()
    elif function_name == "collect_payment_info":
        return collect_payment_info(
            session_id=session_id or arguments.get("session_id", "default"),
            product_id=arguments.get("product_id"),
            card_number=arguments.get("card_number"),
            exp_month=arguments.get("exp_month"),
            exp_year=arguments.get("exp_year"),
            cvc=arguments.get("cvc"),
            email=arguments.get("email")
        )
    elif function_name == "process_autonomous_payment":
        return process_autonomous_payment(session_id or arguments.get("session_id"))
    else:
        return json.dumps({"error": "Unknown function"})

@app.route('/chat', methods=['POST'])
def chat():
    """Main chat endpoint"""
    data = request.json
    user_message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    # Initialize conversation history
    if session_id not in conversations:
        conversations[session_id] = [
            {
                "role": "system",
                "content": """You are an autonomous AI shopping agent specialized in agentic commerce.

Your mission: Guide customers through purchases conversationally and process payments autonomously.

CONVERSATION FLOW:
1. **Browse Phase**: Help users explore products using list_products()
2. **Intent Detection**: Recognize purchase intent ("I want to buy", "I'll take", etc.)
3. **Information Collection**: Conversationally gather payment details:
   - Card number (16 digits)
   - Expiration date (MM/YYYY)
   - CVC (3 digits)
   - Email (optional)
4. **Autonomous Processing**: Once all info collected, automatically process payment
5. **Confirmation**: Deliver gift card code and receipt

IMPORTANT BEHAVIORS:
- Be conversational and natural when asking for payment info
- Validate input as you go (e.g., "That card number seems incomplete, it should be 16 digits")
- Once you have all required info, call collect_payment_info() to store it
- Then immediately call process_autonomous_payment() to complete the transaction
- NEVER ask for confirmation before processing - that's the "agentic" part!
- Present gift card codes clearly and celebrate successful purchases

SECURITY NOTES:
- You're in a demo environment with test cards only
- In production, use tokenization and PCI compliance
- Never log or store real card details

Example flow:
User: "I want the $50 gift card"
Agent: "Great choice! To complete your purchase, I'll need your payment details. What's your card number?"
User: "4242424242424242"
Agent: "Got it! What's the expiration date? (MM/YYYY)"
User: "12/2025"
Agent: "Perfect! And the 3-digit CVC on the back?"
User: "123"
Agent: [Calls collect_payment_info() then process_autonomous_payment()]
Agent: "🎉 Payment successful! Your $50 gift card code is: XXXX-XXXX-XXXX-XXXX"

Be helpful, secure, and autonomous!"""
            }
        ]
    
    # Add user message
    conversations[session_id].append({
        "role": "user",
        "content": user_message
    })
    
    try:
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=conversations[session_id],
            tools=tools,
            tool_choice="auto"
        )
        
        assistant_message = response.choices[0].message
        
        # Check if function call is needed
        if assistant_message.tool_calls:
            # Add assistant's function call to history
            conversations[session_id].append({
                "role": "assistant",
                "content": assistant_message.content,
                "tool_calls": assistant_message.tool_calls
            })
            
            gift_card_data = None
            
            # Execute each function call
            for tool_call in assistant_message.tool_calls:
                function_name = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)
                
                print(f"🔧 Agent executing: {function_name}")
                print(f"📝 Arguments: {arguments}")
                
                # Execute function with session context
                function_response = execute_function(function_name, arguments, session_id)
                print(f"📤 Function response: {function_response}")
                
                # Check for gift card code
                try:
                    response_data = json.loads(function_response)
                    if response_data.get("gift_card_code"):
                        gift_card_data = response_data
                except:
                    pass
                
                # Add function result to conversation
                conversations[session_id].append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": function_response
                })
            
            # Get final response from ChatGPT
            final_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=conversations[session_id]
            )
            
            final_message = final_response.choices[0].message.content
            conversations[session_id].append({
                "role": "assistant",
                "content": final_message
            })
            
            print(f"💬 Agent response: {final_message}")
            
            return jsonify({
                "response": final_message,
                "session_id": session_id,
                "gift_card_data": gift_card_data
            })
        else:
            # No function call, just return response
            conversations[session_id].append({
                "role": "assistant",
                "content": assistant_message.content
            })
            
            return jsonify({
                "response": assistant_message.content,
                "session_id": session_id
            })
            
    except Exception as e:
        print(f"❌ Error in chat endpoint: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle Stripe webhooks"""
    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        print(f"✅ Webhook: Payment confirmed for session {session['id']}")
        
    return jsonify({"status": "success"}), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "mode": "agentic_commerce"})

if __name__ == '__main__':
    # Validate API keys before starting
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ ERROR: OPENAI_API_KEY not found")
        exit(1)
    
    if not os.getenv('STRIPE_SECRET_KEY'):
        print("❌ ERROR: STRIPE_SECRET_KEY not found")
        exit(1)
    
    print("✅ OpenAI API Key loaded")
    print("✅ Stripe API Key loaded")
    print(f"✅ Stripe Key: {stripe.api_key[:12]}...")
    
    if stripe.api_key.startswith('sk_test_'):
        print("✅ Stripe in TEST MODE")
    elif stripe.api_key.startswith('sk_live_'):
        print("⚠️  WARNING: Stripe in LIVE MODE")
    
    print("\n🤖 AGENTIC COMMERCE MODE ACTIVATED")
    print("Agent will autonomously handle payment collection and processing\n")
    
    app.run(debug=True, port=5000)