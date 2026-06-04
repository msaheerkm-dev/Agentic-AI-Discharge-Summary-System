import os
import tempfile

import streamlit as st

from main import run_patient
from app.services.file_service import FileService


st.set_page_config(
    page_title="Discharge Summary Agent",
    layout="wide"
)

st.title(
    "🏥 Agentic Discharge Summary Generator"
)

uploaded_files = st.file_uploader(
    "Upload Patient PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

patient_id = st.text_input(
    "Patient ID",
    value="patient_1"
)

if st.button("Generate Summary"):

    if not uploaded_files:

        st.error(
            "Upload at least one PDF"
        )

    else:

        with tempfile.TemporaryDirectory() as tmpdir:

            for file in uploaded_files:

                file_path = os.path.join(
                    tmpdir,
                    file.name
                )

                with open(
                    file_path,
                    "wb"
                ) as f:

                    f.write(
                        file.getbuffer()
                    )

            with st.spinner(
                "Running Agent Workflow..."
            ):

                result = run_patient(
                    patient_id,
                    tmpdir
                )

            summary_file = FileService.save_summary(patient_id,result["summary"])
            trace_file = FileService.save_trace(patient_id,result["trace"])
            st.success("Summary Generated and Saved")
            st.info(f"Summary: {summary_file}")
            st.info(f"Trace: {trace_file}")

            st.subheader(
                "Discharge Summary"
            )

            st.json(
                result["summary"]
            )
