# llm_engine.py
def generate_text(prompt: str) -> str:
    """
    Fake LLM engine for testing.
    It just returns a sample legal document based on the prompt.
    """
    return f"""
TITLE: Sample Loan Agreement

This is a sample Loan Agreement based on your prompt:
{prompt}

1. Parties: Lender and Borrower
2. Loan Terms: As described
3. Interest Rate: As described
4. Repayment Schedule: Monthly
5. Default Conditions: Standard
6. Governing Law: India
7. Signature Blocks: Provided
"""
