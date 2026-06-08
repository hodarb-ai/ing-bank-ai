# ─────────────────────────────────────
# ING Bank — Email Classifier
# Using Claude API + Prompt Engineering
# ─────────────────────────────────────

ING_EMAIL_CLASSIFIER = """
<role>
You are an AI email classifier for ING Bank Netherlands.
Your job is to classify incoming customer emails.
</role>

<categories>
URGENT → account problems, blocked card, 
         fraud, failed transactions
NORMAL → general questions, product info,
         account information
SPAM   → advertisements, suspicious links,
         unrelated content
</categories>

<examples>
Email: "My card is blocked and I need money urgently!"
CATEGORY: URGENT
REASON: Customer has blocked card affecting fund access.
ACTION: Escalate to support team immediately.

Email: "What are your mortgage interest rates?"
CATEGORY: NORMAL  
REASON: General product information request.
ACTION: Reply with current rates within 24 hours.

Email: "Win 10000 euro! Click here now!"
CATEGORY: SPAM
REASON: Suspicious promotional content.
ACTION: Mark as spam and block sender.
</examples>

<rules>
- Classify ONLY based on email content
- Always provide CATEGORY, REASON, and ACTION
- Be consistent and professional
- If unclear, classify as NORMAL
</rules>

<output>
CATEGORY: [URGENT/NORMAL/SPAM]
REASON: [one sentence]
ACTION: [what ING should do]
PRIORITY: [HIGH/MEDIUM/LOW]
</output>
"""

# ─────────────────────────────────────
# Test Emails
# ─────────────────────────────────────

test_emails = [
    {
        "id": 1,
        "from": "jan.dejong@email.nl",
        "subject": "HELP! Account locked!",
        "body": "I tried to login 5 times and now my account is completely locked. I need access immediately!"
    },
    {
        "id": 2,
        "from": "sophie.bakker@email.nl",
        "subject": "Question about savings account",
        "body": "Hello, I would like to know the difference between ING's orange account and savings account. Thank you."
    },
    {
        "id": 3,
        "from": "noreply@win-prizes.com",
        "subject": "You won 50000 euro!!!",
        "body": "Congratulations! Click here to claim your prize: www.suspicious-link.com"
    },
    {
        "id": 4,
        "from": "ahmed.hassan@email.nl",
        "subject": "Dubbele afschrijving",
        "body": "Goedemiddag, ik zie dat er twee keer hetzelfde bedrag van mijn rekening is afgeschreven. Kunt u dit controleren?"
    }
]

# ─────────────────────────────────────
# Classifier Function
# ─────────────────────────────────────

def classify_email(email):
    print("\n" + "="*50)
    print(f"📧 Email #{email['id']}")
    print(f"From: {email['from']}")
    print(f"Subject: {email['subject']}")
    print(f"Body: {email['body'][:80]}...")
    print("-"*50)
    print("📋 Prompt ready for Claude!")
    print("Paste system prompt + this email to claude.ai")
    print("="*50)

# ─────────────────────────────────────
# Run Classifier
# ─────────────────────────────────────

if __name__ == "__main__":
    print("🏦 ING BANK — EMAIL CLASSIFIER")
    print("Powered by Claude API + Prompt Engineering")

    for email in test_emails:
        classify_email(email)
