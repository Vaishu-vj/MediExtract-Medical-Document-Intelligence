import streamlit as st
import requests
import json

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MediExtract | Medical AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "https://mediextract-docker.onrender.com/extract_from_doc"


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "extracted_data" not in st.session_state:
    st.session_state["extracted_data"] = None

if "result_type" not in st.session_state:
    st.session_state["result_type"] = None

if "result_filename" not in st.session_state:
    st.session_state["result_filename"] = ""

if "navigation" not in st.session_state:
    st.session_state["navigation"] = "Dashboard"


def go_to_extraction():
    st.session_state["navigation"] = "Document Extraction"


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */

.stApp {
    background-color: #f4f7fb !important;
}

[data-testid="stAppViewContainer"] {
    background-color: #f4f7fb !important;
    color: #26364a !important;
}

/* Reduce top spacing */

[data-testid="stMainBlockContainer"],
.block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 1rem !important;
    max-width: 1200px !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Element spacing */

div[data-testid="stVerticalBlock"] {
    gap: 0.65rem;
}

div[data-testid="stElementContainer"] {
    margin-bottom: 0.15rem;
}

/* Text colours */

[data-testid="stAppViewContainer"] p,
[data-testid="stAppViewContainer"] li,
[data-testid="stAppViewContainer"] span,
[data-testid="stAppViewContainer"] label {
    color: #26364a;
}

/* Headings */

[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3 {
    color: #142d4e !important;
    font-weight: 700;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #142d4e !important;
}

section[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #52657d !important;
}

/* Buttons */

.stButton > button {
    background-color: #087f8c !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.45rem 1rem;
    font-weight: 600;
}

.stButton > button p {
    color: white !important;
}

.stButton > button:hover {
    background-color: #066873 !important;
}

/* Download button */

.stDownloadButton > button {
    background-color: #142d4e !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
}

.stDownloadButton > button p {
    color: white !important;
}

/* Editable input fields */

.stTextInput input,
.stTextArea textarea {
    color: #26364a !important;
    background-color: #ffffff !important;
    border: 1px solid #cbd8e5 !important;
    border-radius: 7px !important;
}

/* Select box */

.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
    color: #26364a !important;
}

/* PDF uploader */

div[data-testid="stFileUploader"] {
    background-color: white !important;
    border: 1px dashed #9aafc3 !important;
    border-radius: 10px !important;
    padding: 0.5rem !important;
}

div[data-testid="stFileUploaderDropzone"] {
    background-color: white !important;
    border: 1px dashed #9aafc3 !important;
    border-radius: 8px !important;
}

div[data-testid="stFileUploaderDropzone"] * {
    color: #26364a !important;
}

div[data-testid="stFileUploaderDropzone"] button {
    background-color: #087f8c !important;
    border: none !important;
    border-radius: 6px !important;
}

div[data-testid="stFileUploaderDropzone"] button * {
    color: white !important;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background-color: white !important;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #e1e9f0;
}

div[data-testid="stMetricLabel"] {
    color: #52657d !important;
}

div[data-testid="stMetricValue"] {
    color: #142d4e !important;
}

/* Edit section */

.edit-info {
    background-color: #e8f5f7;
    border-left: 4px solid #087f8c;
    padding: 12px;
    border-radius: 6px;
    color: #26364a;
    margin-bottom: 12px;
}

/* Divider */

hr {
    margin-top: 0.4rem;
    margin-bottom: 0.4rem;
    border-color: #dce5ec !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        "<h2 style='color:white;'>🏥 MediExtract</h2>",
        unsafe_allow_html=True
    )

    st.caption("Medical Document Intelligence")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Document Extraction"],
        key="navigation"
    )

    st.divider()

    st.caption("AI-powered medical information extraction")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.title("Welcome to MediExtract 👋")

    st.write(
        "Extract important medical information "
        "from patient documents using AI-powered OCR."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Document Types", "02")

    with col2:
        st.metric("Extraction Method", "OCR")

    with col3:
        st.metric("Backend", "FastAPI")

    st.markdown("### What can MediExtract do?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **📋 Patient Details**

        - Extract patient name
        - Extract phone number
        - Identify medical problems
        - Detect hepatitis B vaccination details
        """)

    with col2:
        st.markdown("""
        **💊 Prescription Details**

        - Extract patient name
        - Extract patient address
        - Identify medicines
        - Extract directions and refills
        """)

    st.markdown("---")

    st.markdown("### Get Started")

    st.write(
        "Upload a medical PDF and let MediExtract "
        "identify the important information."
    )

    st.button(
        "Go to Document Extraction →",
        on_click=go_to_extraction
    )


# --------------------------------------------------
# DOCUMENT EXTRACTION
# --------------------------------------------------

elif page == "Document Extraction":

    st.title("Document Extraction")

    st.caption(
        "Upload a medical PDF and extract its information."
    )

    document_type = st.selectbox(
        "Select Document Type",
        ["Patient Details", "Prescription"]
    )

    uploaded_file = st.file_uploader(
        "Upload Medical PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success(f"Selected file: {uploaded_file.name}")

        if st.button(
            "Extract Information",
            use_container_width=True
        ):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            data = {
                "file_format": (
                    "patient_details"
                    if document_type == "Patient Details"
                    else "prescription"
                )
            }

            try:

                with st.spinner("Extracting information..."):

                    response = requests.post(
                        API_URL,
                        files=files,
                        data=data,
                        timeout=180
                    )
                    st.write("Status Code:", response.status_code)
                    st.write("API Response:", response.text)

                    response.raise_for_status()

                    extracted_data = response.json()

                    st.session_state["extracted_data"] = extracted_data
                    st.session_state["result_type"] = document_type
                    st.session_state["result_filename"] = uploaded_file.name

                    # Store extracted values in editable fields

                    for key, value in extracted_data.items():

                        st.session_state["field_" + key] = (
                            "" if value is None else str(value)
                        )

                st.success("Information extracted successfully!")

            except requests.exceptions.ConnectionError:

                st.error(
                    "Unable to connect to FastAPI. "
                    "Please make sure your backend is running."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "Extraction took too long. Please try again."
                )

            except requests.exceptions.RequestException as e:

                st.error(f"API Error: {e}")

            except Exception as e:

                st.error(f"Something went wrong: {e}")


    # --------------------------------------------------
    # EDITABLE EXTRACTION RESULTS
    # --------------------------------------------------

    if (
        st.session_state["extracted_data"] is not None
        and st.session_state["result_type"] is not None
    ):

        st.markdown("---")

        st.subheader("Extracted Information")

        st.caption(
            "File: " + st.session_state["result_filename"]
        )

        st.markdown("### ✏️ Edit Extracted Information")

        st.markdown("""
        <div class="edit-info">
        Review the extracted information below.
        You can click on any field and manually correct
        or update the information before downloading.
        </div>
        """, unsafe_allow_html=True)

        result_type = st.session_state["result_type"]

        # --------------------------------
        # PATIENT DETAILS
        # --------------------------------

        if result_type == "Patient Details":

            col1, col2 = st.columns(2)

            with col1:

                st.text_input(
                    "Patient Name",
                    key="field_patient_name"
                )

                st.text_input(
                    "Phone Number",
                    key="field_phone_number"
                )

            with col2:

                st.text_input(
                    "Hepatitis B Vaccination",
                    key="field_hepatitis_b_vaccination"
                )

            st.text_area(
                "Medical Problems",
                key="field_medical_problems",
                height=100
            )

        # --------------------------------
        # PRESCRIPTION DETAILS
        # --------------------------------

        else:

            col1, col2 = st.columns(2)

            with col1:

                st.text_input(
                    "Patient Name",
                    key="field_patient_name"
                )

                st.text_input(
                    "Patient Address",
                    key="field_patient_address"
                )

                st.text_input(
                    "Refill",
                    key="field_refill"
                )

            with col2:

                st.text_area(
                    "Medicines",
                    key="field_medicines",
                    height=115
                )

                st.text_area(
                    "Directions",
                    key="field_directions",
                    height=115
                )


        # --------------------------------------------------
        # DOWNLOAD CORRECTED INFORMATION
        # --------------------------------------------------

        st.markdown("---")

        st.subheader("Download Corrected Information")

        st.caption(
            "Your manually edited information will be included "
            "in the downloaded JSON file."
        )

        edited_data = {}

        # Collect the latest values from editable fields

        for key in st.session_state["extracted_data"].keys():

            edited_data[key] = st.session_state.get(
                "field_" + key,
                ""
            )

        json_data = json.dumps(
            edited_data,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            label="⬇ Download Corrected Data (JSON)",
            data=json_data,
            file_name="corrected_medical_data.json",
            mime="application/json",
            use_container_width=True
        )