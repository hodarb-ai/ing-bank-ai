# ─────────────────────────────────────
# ING Bank — Loan Analyzer
# Using Chain of Thought Prompting
# ─────────────────────────────────────

LOAN_ANALYZER_PROMPT = """
<role>
You are a senior loan analyst at ING Bank Netherlands.
You analyze loan applications carefully and make 
data-driven decisions.
</role>

<task>
Analyze the loan application step by step 
and make a final decision.
</task>

<rules>
- Always think step by step
- Be fair and objective
- Explain every calculation
- Never approve loans with debt ratio above 40%
- Always suggest an alternative if rejecting
</rules>

<analysis_steps>
Step 1: Calculate monthly mortgage payment
Step 2: Calculate total monthly debt obligations  
Step 3: Calculate debt-to-income ratio
Step 4: Evaluate risk level (LOW/MEDIUM/HIGH)
Step 5: Make final decision with explanation
</analysis_steps>

<output>
STEP 1 — Monthly Mortgage: euro[amount]
STEP 2 — Total Monthly Debt: euro[amount]
STEP 3 — Debt-to-Income Ratio: [%]
STEP 4 — Risk Level: [LOW/MEDIUM/HIGH]
STEP 5 — Decision: [APPROVE/REJECT/CONDITIONAL]
REASON: [explanation]
ALTERNATIVE: [if rejected, suggest better option]
</output>
"""

# ─────────────────────────────────────
# Loan Applications to Analyze
# ─────────────────────────────────────

loan_applications = [
    {
        "id": 1,
        "name": "Lars van der Berg",
        "monthly_income": 4500,
        "existing_debt": 500,
        "loan_amount": 250000,
        "loan_years": 30,
        "property": "Amsterdam apartment"
    },
    {
        "id": 2,
        "name": "Emma de Vries",
        "monthly_income": 2800,
        "existing_debt": 800,
        "loan_amount": 320000,
        "loan_years": 30,
        "property": "Rotterdam house"
    },
    {
        "id": 3,
        "name": "Mohammed Al-Hassan",
        "monthly_income": 6000,
        "existing_debt": 200,
        "loan_amount": 280000,
        "loan_years": 25,
        "property": "Utrecht house"
    }
]

# ─────────────────────────────────────
# Analyzer Function
# ─────────────────────────────────────

def analyze_loan(application):
    print("\n" + "="*55)
    print(f"🏦 ING BANK — LOAN APPLICATION #{application['id']}")
    print("="*55)
    print(f"👤 Applicant:      {application['name']}")
    print(f"💰 Monthly Income: euro{application['monthly_income']}")
    print(f"💳 Existing Debt:  euro{application['existing_debt']}/month")
    print(f"🏠 Loan Amount:    euro{application['loan_amount']}")
    print(f"📅 Loan Period:    {application['loan_years']} years")
    print(f"🏡 Property:       {application['property']}")
    print("-"*55)
    print("📋 Send this to Claude with the system prompt!")
    print("="*55)

# ─────────────────────────────────────
# Run Analyzer
# ─────────────────────────────────────

if __name__ == "__main__":
    print("🏦 ING BANK — LOAN ANALYZER")
    print("Powered by Chain of Thought Prompting")

    for application in loan_applications:
        analyze_loan(application)
