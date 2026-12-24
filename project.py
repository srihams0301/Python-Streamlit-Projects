import re
import pandas as pd
import pymupdf
import streamlit as st

st.title("Resume to CSV")

files = st.file_uploader(
    "Upload PDF resumes",
    type="pdf",
    accept_multiple_files=True
)


def pdf_text(uploaded):
    with pymupdf.open(
        stream=uploaded.getvalue(),
        filetype="pdf"
    ) as doc:
        return "\n".join(page.get_text() for page in doc)


def extract_details(text):
    email = re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text)
    phone = re.search(r"(?<!\d)[6-9]\d{9}(?!\d)", text)

    name = next(
        (s.strip() for s in text.splitlines() if s.strip()),
        ""
    )

    return {
        "Name": name,
        "Email": email.group(0) if email else "",
        "Phone": phone.group(0) if phone else ""
    }


if files:
    rows = [extract_details(pdf_text(f)) for f in files]

    edited = st.data_editor(
        pd.DataFrame(rows),
        hide_index=True
    )

    st.download_button(
        "Download CSV",
        edited.to_csv(index=False),
        "resumes.csv",
        "text/csv"
    )