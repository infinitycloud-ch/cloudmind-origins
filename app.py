import streamlit as st
import os

st.title("Upload File to JupyterLab")

uploaded_file = st.file_uploader("Choose a file to upload", type=["sh", "py", "txt", "csv", "ipynb"])

if uploaded_file is not None:
    # Save the uploaded file to a temporary location
    temp_file_path = os.path.join("/tmp", uploaded_file.name)
    with open(temp_file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.write(f"File {uploaded_file.name} uploaded successfully to temporary location.")

    target_path = st.text_input("Enter the target path in JupyterLab pod (e.g., /home/jovyan/work/)")

    if st.button("Upload to JupyterLab"):
        if target_path:
            # Run the upload script
            os.system(f"./upload_to_jupyter.sh {temp_file_path} {target_path}")
            st.write(f"File {uploaded_file.name} uploaded to JupyterLab pod at {target_path}.")
        else:
            st.error("Please enter a target path.")