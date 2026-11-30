## MediExtract | Medical Document Intelligence ##

MediExtract is a Python-based medical document extraction application that uses Optical Character Recognition (OCR) to extract structured information from medical PDF documents.

The application provides a simple interface for uploading medical documents, selecting an extraction type, reviewing extracted information, editing the results, and downloading the extracted data as JSON.

### Features

- Patient Details Extraction: Extracts patient information such as name, phone number, medical problems, and hepatitis B vaccination details.
- Prescription Extraction: Extracts patient name, address, medicines, directions, and refill information.
- PDF Upload: Upload medical documents in PDF format.
- Editable Results: Review and modify extracted information through the interface.
- JSON Download: Download the extracted or corrected information in JSON format.
- Interactive Dashboard: Provides a simple interface for accessing the document extraction functionality.

### Technologies Used

Technology| Purpose
Python| Core programming language
FastAPI| Backend API
Streamlit| Frontend interface
Tesseract OCR| Text recognition
Poppler| PDF-to-image conversion
OpenCV| Image preprocessing
PyTesseract| Python integration for Tesseract
pdf2image| PDF page conversion

### Project Structure

medical-project/
│
├── backend/
│   ├── src/
│   │   ├── extractor.py
│   │   ├── main.py
│   │   ├── parser_generic.py
│   │   ├── parser_patient_details.py
│   │   ├── parser_prescription.py
│   │   └── util.py
│   │
│   ├── tests/
│   │   ├── test_details_parser.py
│   │   └── test_prescription_parser.py
│   │
│   ├── uploads/
│   └── requirements.txt
│
├── frontend/
│   └── app.py
│
├── screenshots/
│   ├── dashboard.png
│   ├── document_extraction.png
│   └── prescription_extraction.png
│
├── .gitignore
└── README.md

## Application Screenshots

### Dashboard

![MediExtract Dashboard](./screenshots/dashboard.png)

### Document Extraction

![Document Extraction](./screenshots/document_extraction.png)

### Prescription Extraction

![Prescription Extraction](./screenshots/prescription_extraction.png)

### Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project directory:

cd medical-project

2. Create a Virtual Environment

python -m venv .venv

Activate the environment on Windows:

.venv\Scripts\activate

3. Install Python Dependencies

pip install -r requirements.txt

4. Install External Dependencies

MediExtract requires the following external tools:

- Tesseract OCR: Used for recognizing text from document images.
- Poppler: Used for converting PDF pages into images.

Install both tools separately on your system.

5. Configure Installation Paths

After installing the external dependencies, update the paths in the backend code to match your local installation directories.

Tesseract path:

pytesseract.pytesseract.tesseract_cmd = r"YOUR_TESSERACT_INSTALLATION_PATH"

Poppler path:

POPPLER_PATH = r"YOUR_POPPLER_LIBRARY_BIN_PATH"

The paths in the original source code are specific to the developer's Windows environment. Update them before running the application.

### Running the Application

1. Start the FastAPI Backend

Open a terminal in the project root and run:

uvicorn src.main:app --reload

The backend API will be available at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

2. Start the Streamlit Frontend

Open another terminal in the project root and run:

streamlit run frontend/app.py

The application will open in your browser.

### How It Works

1. Upload a medical PDF document.
2. Select the extraction type: Patient Details or Prescription.
3. The frontend sends the document to the FastAPI backend.
4. The backend converts the PDF page into an image using Poppler.
5. OpenCV preprocessing prepares the image for OCR.
6. Tesseract OCR recognizes the text.
7. The appropriate parser extracts the required information.
8. The frontend displays the structured results for review and editing.
9. Download the final information as a JSON file.

### Project Scope

MediExtract is an academic MVP/prototype developed to demonstrate medical document text extraction using OCR and Python-based backend technologies.

The current implementation has been tested with sample patient details and prescription documents. Extraction accuracy may vary depending on document layout, image quality, and text formatting.

### Future Improvements

- Support for additional medical document formats and layouts.
- Improved OCR accuracy and document preprocessing.
- Multi-page PDF processing.
- More robust data validation and extraction.

