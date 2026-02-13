import streamlit as st
from pathlib import Path
from core.readers import read_from_contract
from core.utils import load_yaml, last_24_months, this_month

COMPANIES_LIST_PATH = "./config/companies.yml"
DATA_CONTRACTS_DIR = "./data_contracts/"

st.title("Check File Upload")

# input dropdowns
companies = load_yaml(COMPANIES_LIST_PATH)
company_names = [c["name"] for c in companies]

selected_company = st.selectbox("Select a company", company_names)

required_files = next(c for c in companies if c["name"] == selected_company).get(
    "required_files"
)
selected_file = st.selectbox("Select file type", required_files)

offer_month_history = st.checkbox("Offer Historical Months", False)
if offer_month_history:
    selected_month = st.selectbox(
        "Select month (YYYYMM)",
        last_24_months(),
        index=0,  # newest month selected automatically
    )
else:
    selected_month = this_month()
    st.write(f"Using currently active month: {selected_month}")

file = st.file_uploader("Upload file")

if file:
    if st.button("Check"):
        contract = load_yaml(f"./data_contracts/{selected_file}.yml")
        st.write(contract)
        df = read_from_contract(file, contract)
        st.dataframe(df)
