import streamlit as st
import pandas as pd
from modules.email_gate import email_gate
from modules import optimal_recommendation as opt
from modules.nl_interface import get_answer_from_question
import json

st.set_page_config(page_title="AI-RAKLI", layout="wide")
email_gate()

# Step 2: Market selection (only if not already chosen)
if "market_selected" not in st.session_state:

    st.title("🌍 Welcome to AI-RAKLI")
    st.write("Before we start, let's choose the market you want to explore:")

    # First filter: Entity
    entity = st.selectbox("Select Entity", ["TB", "HS"])

    # Second filter: Country (depends on Entity)
    if entity == "TB":
        country = st.selectbox("Select Country", ["UAE", "EG", "QA"])
    else:
        country = st.selectbox("Select Country", ["SA"])

    if st.button("Continue"):
        st.session_state.selected_entity = entity
        st.session_state.selected_country = country

        if entity == "TB" and country == "UAE":
            st.session_state.market_selected = True
            st.rerun()
        else:
            st.session_state.market_selected = False
            st.rerun()

# Step 3: Routing after selection
if "market_selected" in st.session_state:
    if st.session_state.market_selected:
        # Continue to actual application
        st.success(f"✅ Loaded for {st.session_state.selected_entity} - {st.session_state.selected_country}")
        # Place your main app content here
        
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

        # elif menu == "Natural Language Query Interface":
        #     st.info("Natural Language Query Interface coming soon.")

        elif menu == "Natural Language Query Interface":
            st.title("Natural Language Query Interface")

            if "chat_history" not in st.session_state:
                st.session_state.chat_history = []

            question = st.text_input("Ask me anything about your credit policy:")

            if st.button("Send") and question.strip():
                st.session_state.chat_history.append({"role": "user", "content": question})
                answer = get_answer_from_question(question)
                st.session_state.chat_history.append({"role": "bot", "content": answer})

            for chat in st.session_state.chat_history:
                if chat["role"] == "user":
                    st.markdown(f"**You:** {chat['content']}")
                else:
                    st.markdown(f"**AI-Rakli:** {chat['content']}")



    else:
        # Funny "under construction" screen
        st.markdown(
            """
            <div style="text-align:center; margin-top:50px;">
                <h1>🚧 Application Under Construction 🚧</h1>
                <p style="font-size:20px;">We’re still building the magic for your chosen market!</p>
                <img src="https://i.giphy.com/media/3o6Zt8MgUuvSbkZYWc/giphy.webp" width="300">
                <p>Come back soon... or bring coffee, we might finish faster ☕</p>
            </div>
            """,
            unsafe_allow_html=True
        )

