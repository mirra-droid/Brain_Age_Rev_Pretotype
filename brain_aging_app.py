import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import nibabel as nib
import plotly.express as px

st.set_page_config(page_title="Brain Aging Analyzer", layout="wide")

st.title("Brain Aging Analyzer Prototype")

# --- Sidebar Menu ---
menu = ["Home", "Upload Omics Data", "Upload Neuroimaging Data", "Analysis"]
choice = st.sidebar.selectbox("Menu", menu)

# --- Home ---
if choice == "Home":
    st.write("Welcome! Use the sidebar to upload datasets and visualize results.")

# --- Upload Omics Data ---
elif choice == "Upload Omics Data":
    st.subheader("Upload Your Multi-Omics CSV/TSV File")
    omics_file = st.file_uploader("Choose a CSV/TSV file", type=["csv", "tsv"])
    
    if omics_file:
        if omics_file.name.endswith(".csv"):
            df = pd.read_csv(omics_file)
        else:
            df = pd.read_csv(omics_file, sep="\t")
        st.success("Omics data loaded!")
        st.dataframe(df.head())
        st.write("Columns:", df.columns.tolist())

# --- Upload Neuroimaging Data ---
elif choice == "Upload Neuroimaging Data":
    st.subheader("Upload Neuroimaging Data (.nii or .nii.gz)")
    nii_file = st.file_uploader("Choose a NIfTI file", type=["nii", "nii.gz"])
    
    if nii_file:
        img = nib.load(nii_file)
        data = img.get_fdata()
        st.success("Neuroimaging data loaded!")
        st.write("Shape:", data.shape)
        
        # Show a middle slice
        slice_idx = data.shape[2] // 2
        fig, ax = plt.subplots()
        ax.imshow(data[:, :, slice_idx], cmap="gray")
        ax.set_title(f"Middle slice (axis 2, index {slice_idx})")
        st.pyplot(fig)

# --- Analysis ---
elif choice == "Analysis":
    st.subheader("Data Analysis and Visualizations")
    
    # Basic demo for omics data if uploaded
    if 'df' in locals():
        st.write("Generating basic plots for Omics Data")
        numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
        if numeric_cols:
            col = st.selectbox("Select numeric column to visualize", numeric_cols)
            fig, ax = plt.subplots()
            sns.histplot(df[col], kde=True, ax=ax)
            ax.set_title(f"Distribution of {col}")
            st.pyplot(fig)
        else:
            st.write("No numeric columns found in uploaded omics data.")
    
    # Neuroimaging example
    if 'data' in locals():
        st.write("Neuroimaging: Show 3D volume stats")
        st.write("Min:", np.min(data), "Max:", np.max(data), "Mean:", np.mean(data))
        st.write("Simple 3D slice plot example:")
        slice_idx = data.shape[2] // 2
        fig = px.imshow(data[:, :, slice_idx])
        st.plotly_chart(fig)
