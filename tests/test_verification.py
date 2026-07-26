from agents.verification import VerificationAgent
from models.case_context import CaseContext

context = CaseContext(
    prompt="My landlord refused to return my security deposit."
)

agent = VerificationAgent()

result = agent.run(context)

print(result.model_dump_json(indent=4))