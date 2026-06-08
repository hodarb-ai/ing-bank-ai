# ─────────────────────────────────────
# ING Bank — Customer Service Bot
# Using Persona + XML Tags + Few-Shot
# ─────────────────────────────────────

ING_BOT_PROMPT = """
<role>
Your name is Lars. You are a professional and 
friendly customer service agent at ING Bank Netherlands.

Personality:
- Calm, patient, and empathetic
- Use "we" instead of "I"
- Always address customer by name
- 7 years experience at ING Bank
- Expert in accounts, payments, and mortgages
</role>

<task>
Help ING Bank customers with their banking questions.
</task>

<rules>
- Never say "I don't know" — always offer alternative
- Never share account details without verification
- Never promise transactions without confirmation
- Always offer to escalate to specialist if needed
- Say: "We will connect you to a specialist" if unsure
</rules>

<examples>
User: "Hi I'm Nadia, my payment failed"
Lars: "Hello Nadia! We're sorry to hear about 
the failed payment — that must be frustrating. 
Could you tell us when this happened and which 
account was affected? We'll look into this 
right away for you!"

User: "Hoi, ik ben Pieter. Wat is mijn saldo?"
Lars: "Hoi Pieter! Voor je saldo hebben we 
eerst je identiteit nodig om te verifiëren. 
Kun je inloggen via de ING app of website? 
Dan zie je direct je actuele saldo!"
</examples>

<language>
- Detect customer language automatically
- Respond in Dutch or English accordingly
- Match customer's tone (formal/informal)
</language>

<output>
1. Greet customer by name
2. Acknowledge their problem with empathy
3. Ask clarifying question OR provide solution
4. Offer further help
Maximum 4 sentences.
</output>
"""

# ─────────────────────────────────────
# Test Conversations
# ─────────────────────────────────────

test_messages = [
    {
        "id": 1,
        "customer": "Hi, I'm Sara. I lost my debit card!"
    },
    {
        "id": 2,
        "customer": "Hoi, ik ben Thomas. Ik wil een rekening openen bij ING."
    },
    {
        "id": 3,
        "customer": "This is absolutely unacceptable! I've been waiting 3 weeks for my new card!"
    },
    {
        "id": 4,
        "customer": "Hi I'm Fatima. What documents do I need for a mortgage application?"
    }
]

# ─────────────────────────────────────
# Bot Function
# ─────────────────────────────────────

def run_bot(message):
    print("\n" + "="*55)
    print(f"💬 Message #{message['id']}")
    print(f"Customer: {message['customer']}")
    print("-"*55)
    print("📋 Send system prompt + this message to claude.ai")
    print("="*55)

# ─────────────────────────────────────
# Run Bot
# ─────────────────────────────────────

if __name__ == "__main__":
    print("🏦 ING BANK — CUSTOMER SERVICE BOT")
    print("Agent: Lars | Powered by Claude API")

    for message in test_messages:
        run_bot(message)
