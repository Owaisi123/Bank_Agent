from pydantic import BaseModel
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Guardrail model
class SafeOutput(BaseModel):
    is_safe: bool
    message: str

# Guardrail agent
def guardrail_agent_check(user_input):
    unsafe_words = ["hack", "steal", "scam"]
    if any(word in user_input.lower() for word in unsafe_words):
        return SafeOutput(is_safe=False, message="Unsafe content detected.")
    return SafeOutput(is_safe=True, message=user_input)

# Bank Agent class
class BankAgent:
    def __init__(self, user_authenticated=False):
        self.balance = 1000.00
        self.user_authenticated = user_authenticated

    def authenticate_user(self, pin):
        if pin == "1234":
            self.user_authenticated = True
            return "✅ Authentication successful!"
        else:
            return "❌ Invalid PIN, please try again."

    def check_balance(self):
        if not self.user_authenticated:
            return "⚠ Please authenticate first."
        return f"💰 Your current balance is ${self.balance:.2f}."

    def transfer_funds(self, amount, target_account):
        if not self.user_authenticated:
            return "⚠ Please authenticate first."
        if amount <= 0:
            return "❌ Transfer amount must be positive."
        if amount > self.balance:
            return "❌ Insufficient balance."
        if len(target_account) != 10 or not target_account.isdigit():
            return "❌ Target account number must be 10 digits."

        confirmation = input(f"Do you confirm transfer of ${amount} to account {target_account}? (yes/no): ")
        if confirmation.lower() != 'yes':
            return "❌ Transfer cancelled."

        self.balance -= amount
        return f"✅ Transfer of ${amount:.2f} to account {target_account} successful. New balance is ${self.balance:.2f}."

    def request_loan_info(self):
        return "🏦 Our current loan rates start at 5% APR. Would you like to speak to a loan specialist? (yes/no)"

    def handoff_agent(self, issue_type):
        if issue_type == 'complaint':
            return "📞 Connecting you to a customer service agent now..."
        elif issue_type == 'technical':
            return "🛠 Connecting you to technical support..."
        else:
            return "🤝 I'm sorry, I cannot handle that request. Connecting you to a human agent..."

# Main execution
if __name__ == "__main__":
    agent = BankAgent()

    # Authenticate
    pin_input = input("Enter your 4-digit PIN: ")
    guard_check = guardrail_agent_check(pin_input)
    if not guard_check.is_safe:
        print("❌ Input blocked by guardrail.")
    else:
        print(agent.authenticate_user(pin_input))
        print(agent.check_balance())

        # Transfer example
        print(agent.transfer_funds(100, "1234567890"))

        # Loan info
        print(agent.request_loan_info())

        # Handoff example
        print(agent.handoff_agent("complaint"))
