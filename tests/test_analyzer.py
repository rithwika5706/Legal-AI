from crews.input_collector_crew import InputCollectorCrew
from crews.analyzer_crew import AnalyzerCrew

collector = InputCollectorCrew()

context = collector.run(
    prompt="""
My landlord is refusing to return my ₹50,000 security deposit.

I vacated the apartment on 2 June.

He promised to return it within one week.

Two months have passed.

I have WhatsApp chats as proof.
""",
    documents=[],
    extracted_text="",
    metadata={}
)

analyzer = AnalyzerCrew()

analysis = analyzer.run(context)

print(analysis.model_dump_json(indent=2))