from agents.missing_info import MissingInformationAgent
from models.case_context import CaseContext


def main():
    context = CaseContext(
        summary="""
Rahul was terminated from his company without any notice.
He claims the termination was illegal.
""",
        analysis="""
Domain: Labour Law

Parties:
- Rahul (Employee)
- ABC Pvt Ltd (Employer)

Facts:
- Employment terminated.
- No notice given.

Evidence:
- Termination email.

Requested Relief:
- Reinstatement.
""",
        rag_results="""
Industrial Disputes Act:
Termination of a workman generally requires compliance with statutory procedures.
Notice, compensation, and employer-employee relationship are important.
"""
    )

    agent = MissingInformationAgent()

    result = agent.run(context)

    print("\n===== Missing Information =====")
    print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()