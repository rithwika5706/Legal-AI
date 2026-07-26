from pathlib import Path
import os
import tempfile

import streamlit as st

from tools.file_loader import FileLoader

from crews.input_collector_crew import InputCollectorCrew
from crews.analyzer_crew import AnalyzerCrew
from crews.missing_info_crew import MissingInformationCrew
from crews.classifier_crew import ClassifierCrew
from crews.researcher_crew import ResearchCrew
from crews.precedent_crew import PrecedentCrew
from crews.legal_reasoning_crew import LegalReasoningCrew
from crews.draft_generator_crew import DraftGeneratorCrew
from crews.verification_crew import VerificationCrew


st.set_page_config(
    page_title="Legal AI Assistant",
    page_icon="⚖️",
    layout="wide",
)

st.title("⚖️ Legal AI Assistant")
st.caption("AI-powered Legal Analysis using Multi-Agent Architecture")

st.divider()

user_prompt = st.text_area(
    "Describe your legal issue",
    height=220,
    placeholder="Explain your legal problem in as much detail as possible..."
)

uploaded_files = st.file_uploader(
    "Upload Supporting Documents",
    type=[
        "pdf",
        "docx",
        "txt",
        "png",
        "jpg",
        "jpeg",
    ],
    accept_multiple_files=True,
)

if st.button("Analyze Case", type="primary"):

    if not user_prompt.strip():
        st.error("Please describe your legal problem.")
        st.stop()

    temp_paths = []

    try:

        # ----------------------------------------------------
        # Save Uploaded Files
        # ----------------------------------------------------

        for uploaded_file in uploaded_files:

            suffix = os.path.splitext(uploaded_file.name)[1]

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix
            ) as temp_file:

                temp_file.write(uploaded_file.getbuffer())
                temp_paths.append(temp_file.name)

        progress = st.progress(0)
        status = st.empty()

        # ----------------------------------------------------
        # Load Documents
        # ----------------------------------------------------

        status.info("Loading Documents...")

        documents = []

        for i, path in enumerate(temp_paths):

            docs = FileLoader.load(
                Path(path),
                upload_order=i + 1,
            )

            documents.extend(docs)

        metadata = {
            "total_files": len(temp_paths),
            "total_pages": len(documents),
        }

        # ----------------------------------------------------
        # Input Collector
        # ----------------------------------------------------

        status.info("Collecting Inputs...")

        input_collector = InputCollectorCrew()

        context = input_collector.run(
            prompt=user_prompt,
            documents=documents,
            metadata=metadata,
        )

        progress.progress(10)

        # ----------------------------------------------------
        # Analyzer
        # ----------------------------------------------------

        status.info("Analyzing Case...")

        analyzer = AnalyzerCrew()

        context.analysis = analyzer.run(context)

        progress.progress(20)

        # ----------------------------------------------------
        # Missing Information
        # ----------------------------------------------------

        status.info("Checking Missing Information...")

        missing = MissingInformationCrew()

        context.missing_information = missing.run(context)

        progress.progress(30)

        # ----------------------------------------------------
        # Classification
        # ----------------------------------------------------

        status.info("Classifying Legal Domain...")

        classifier = ClassifierCrew()

        context.classification = classifier.run(context)

        progress.progress(40)

        # ----------------------------------------------------
        # Research
        # ----------------------------------------------------

        status.info("Performing Legal Research...")

        researcher = ResearchCrew()

        context.research_result = researcher.run(context)

        progress.progress(55)

        # ----------------------------------------------------
        # Precedent Analysis
        # ----------------------------------------------------

        status.info("Finding Relevant Precedents...")

        precedent = PrecedentCrew()

        context.precedent_result = precedent.run(context)

        progress.progress(70)

        # ----------------------------------------------------
        # Legal Reasoning
        # ----------------------------------------------------

        status.info("Generating Legal Reasoning...")

        reasoning = LegalReasoningCrew()

        context.reasoning_result = reasoning.run(context)

        progress.progress(82)

        # ----------------------------------------------------
        # Draft Generation
        # ----------------------------------------------------

        status.info("Generating Legal Draft...")

        drafter = DraftGeneratorCrew()

        context.draft_result = drafter.run(context)

        progress.progress(92)

        # ----------------------------------------------------
        # Verification
        # ----------------------------------------------------

        status.info("Verifying Final Response...")

        verifier = VerificationCrew()

        context.verification_result = verifier.run(context)

        context.final_response = context.verification_result.final_answer

        progress.progress(100)

        status.success("Analysis Completed Successfully!")

        st.divider()

                # ----------------------------------------------------
        # Display Results
        # ----------------------------------------------------

        with st.expander("📄 Case Summary", expanded=True):
            if context.analysis:
                st.write(context.analysis.summary)

        with st.expander("⚖️ Legal Domain"):
            if context.classification:
                if hasattr(context.classification, "primary_domain"):
                    st.write(context.classification.primary_domain)
                else:
                    st.write(context.classification)

        with st.expander("❓ Missing Information"):
            if context.missing_information:
                st.json(context.missing_information.model_dump())

        with st.expander("📚 Legal Research"):
            if context.research_result:
                if hasattr(context.research_result, "summary"):
                    st.write(context.research_result.summary)
                else:
                    st.write(context.research_result)

        with st.expander("🏛️ Relevant Precedents"):

            if context.precedent_result:

                for p in context.precedent_result.precedents:

                    st.markdown(f"### {p.title}")

                    st.write(f"**Citation:** {p.citation}")
                    st.write(f"**Court:** {p.court}")
                    st.write(f"**Year:** {p.year}")
                    st.write(f"**Legal Principle:** {p.legal_principle}")
                    st.write(f"**Summary:** {p.summary}")

                    st.divider()

        with st.expander("🧠 Legal Reasoning"):
            if context.reasoning_result:
                if hasattr(context.reasoning_result, "reasoning"):
                    st.write(context.reasoning_result.reasoning)
                else:
                    st.write(context.reasoning_result)

        with st.expander("📝 Draft"):
            if context.draft_result:
                if hasattr(context.draft_result, "draft_text"):
                    st.write(context.draft_result.draft_text)
                else:
                    st.write(context.draft_result)

        with st.expander("✅ Verification"):
            if context.verification_result:
                st.write(context.verification_result)

        st.divider()

        st.subheader("Final Verified Response")

        if context.final_response:
            st.write(context.final_response)
        else:
            st.info("Verification completed, but no final response was generated.")

        st.download_button(
            label="📥 Download Response",
            data=context.final_response or "",
            file_name="legal_response.txt",
            mime="text/plain",
        )

    except Exception as e:

        st.error(f"An error occurred:\n\n{e}")

        st.exception(e)

    finally:

        for path in temp_paths:

            try:
                os.remove(path)
            except OSError:
                pass