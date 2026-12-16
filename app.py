from scripts.utils import *

st.set_page_config(
    page_title="MolCalc",
    page_icon="⚗️",
    layout="wide"
)

st.title("⚗️ MolCalc")
st.write("Explore the chemical and physical properties of molecules.")

st.divider()

smiles = st.text_input(
    "Enter a SMILES string",
    placeholder="Example: CCO"
)

if st.button("Calculate Properties", type="primary"):

    results = calculate_properties(smiles)

    if results is None:
        st.error("Invalid SMILES string.")

    else:

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Molecular Structure")
            st.image(results["Structure"])

        with col2:
            st.subheader("Molecular Identity")

            st.metric(
                "Molecular Formula",
                results["Molecular Formula"]
            )

            st.metric(
                "Molecular Weight",
                f"{results['Molecular Weight']:.3f} g/mol"
            )

            st.write("**InChI**")
            st.code(results["InChI"])

            st.write("**InChIKey**")
            st.code(results["InChIKey"])

        st.divider()

        tab1, tab2, tab3, tab4 = st.tabs([
            "Composition",
            "Structural Properties",
            "Physicochemical Properties",
            "Intermolecular Interactions"
        ])

        with tab1:
            st.write("Exact Molecular Weight:",
                     results["Exact Molecular Weight"])

            st.write("Atom Count:", results["Atom Count"])
            st.write("Atomic Symbols:", results["Atomic Symbols"])
            st.write("Atomic Numbers:", results["Atomic Numbers"])

        with tab2:
            st.write("Bond Count:", results["Bond Count"])
            st.write("Ring Count:", results["Ring Count"])
            st.write("Aromatic Rings:", results["Aromatic Ring Count"])
            st.write("Chiral Centers:", results["Chiral Centers"])
            st.write("Rotatable Bonds:", results["Rotatable Bonds"])

        with tab3:
            st.write("LogP:", round(results["LogP"], 3))
            st.write("TPSA:", results["TPSA"], "Å²")
            st.write("Formal Charge:", results["Formal Charge"])
            st.write("Molar Refractivity:",
                     round(results["Molar Refractivity"], 3))

        with tab4:
            st.write("Hydrogen Bond Donors:",
                     results["Hydrogen Bond Donors"])

            st.write("Hydrogen Bond Acceptors:",
                     results["Hydrogen Bond Acceptors"])