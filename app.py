import streamlit as st
import pandas as pd
from modules.email_gate import email_gate
from modules import optimal_recommendation as opt

st.set_page_config(page_title="AI-RAKLI", layout="wide")
email_gate()

# Sidebar
with st.sidebar:
    st.markdown(
        """
        <div style='text-align:center;'>
            <img src='https://cdn-icons-png.flaticon.com/512/4712/4712104.png' width='65'/>
            <h2 style='margin-bottom:0; font-family: Arial;'>AI-Rakli</h2>
            <small>Credit Risk Simulator</small>
        </div>
        <hr>
        """,
        unsafe_allow_html=True
    )
    menu = st.radio(
        "Navigation",
        ["Policy Recommender", "Natural Language Query Interface"]
    )

# ---------------- POLICY RECOMMENDER ----------------
if menu == "Policy Recommender":
    st.subheader("Policy Recommender")

    rows = [
        ("Grant", "A&B"), ("Grant", "C"), ("Grant", "D+"), ("Grant", "D++"),
        ("Unblock", "A&B"), ("Unblock", "C"), ("Unblock", "D+"), ("Unblock", "D++"),
        ("Activate", "A&B"), ("Activate", "C"), ("Activate", "D+"), ("Activate", "D++"),
        ("Upgrade", "VL"), ("Upgrade", "L"), ("Upgrade", "M"), ("Upgrade", "H"), ("Upgrade", "VH"),
        ("Downgrade", "VL"), ("Downgrade", "L"), ("Downgrade", "M"), ("Downgrade", "H"), ("Downgrade", "VH")
    ]

    default_constraints = "None, 200, 300, 400, 500, 1000"

    if "input_df" not in st.session_state:
        df = pd.DataFrame(rows, columns=["Action", "Segment"])
        df["Credit Limit Constraints"] = default_constraints
        df["Max Number of Customers"] = [10] * len(df)  # Example prefill
        st.session_state.input_df = df

    st.info("Please define credit limit constraints and max number of customers for each policy.")

    edited_df = st.data_editor(
        st.session_state.input_df,
        use_container_width=True,
        num_rows="fixed"
    )

    if st.button("Simulate"):
        st.session_state.input_df = edited_df
        rows_list = edited_df.to_dict(orient="records")
        recs, default_impact, gmv_pen = opt.get_random_recommendations_with_constraints(rows_list)

        # Store results in session state
        st.session_state.output_df = pd.DataFrame(recs)
        st.session_state.simulation_results = {
            "default_impact": default_impact,
            "gmv_pen": gmv_pen
        }

    # Show results if available
    if "output_df" in st.session_state:
        st.markdown("### 📊 Simulation Results")
        st.dataframe(st.session_state.output_df, use_container_width=True)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Default Rate Impact", f"{st.session_state.simulation_results['default_impact']*100:.2f}%")
        with col2:
            st.metric("GMV Penetration", f"{st.session_state.simulation_results['gmv_pen']*100:.2f}%")

elif menu == "Natural Language Query Interface":
    st.info("Natural Language Query Interface coming soon.")
