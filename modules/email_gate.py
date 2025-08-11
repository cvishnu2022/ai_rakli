import streamlit as st

def email_gate():
    """Stops app until user enters valid email."""
    if 'user_email' not in st.session_state:
        st.session_state['user_email'] = None

    if st.session_state['user_email'] is None:
        st.markdown(
            """
            # 🎉 Welcome to **AI-RAKLI**  
            *Your AI-powered Credit Risk Sidekick* 🚀  

            AI-RAKLI helps credit risk officers design, test, and optimize **postpaid portfolio policies**.  
            In just a few clicks, you can explore scenarios, assess risk impacts, and craft winning strategies.  

            ---
            **Please provide your email to begin your journey**
            """
        )
        with st.form('email_form'):
            email = st.text_input('📧 Enter your email', value='')
            submitted = st.form_submit_button('Submit email')

            if submitted:
                if '@' in email and '.' in email:
                    st.session_state['user_email'] = email
                    st.rerun()
                else:
                    st.error('❌ Please enter a valid email address.')
        st.stop()
    # else:
    #     # Minimal top-left header with logo
    #     st.markdown(
    #         """
    #         <div style='display:flex;align-items:center;'>
    #             <img src='https://cdn-icons-png.flaticon.com/512/3135/3135715.png' width='35' style='margin-right:8px;'/>
    #             <h2 style='margin:0;'>AI-Rakli</h2>
    #         </div>
    #         """,
    #         unsafe_allow_html=True
    #     )
