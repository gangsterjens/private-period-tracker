import streamlit as st

from src.login import login_screen
from src.db_connector import DBConnector
from src.create_secrets import create_toml
st.title("Period Tracker")


create_toml()

db = DBConnector()

if not st.user.is_logged_in:
    login_screen()
else:
    st.write(f'fetching for{st.user.sub}')
    user_info = db.get_or_create_user_by_sub(st.user.sub)
    # Now user_info is guaranteed to be present


        


    t1, t2 = st.tabs(["Historikk", "Ny fase"])

    with t1:
        try:
            df = db.get_history(user_info["id"])
            df = df[[
                    'created_at',
                    'start_time',
                    'end_time',
                    'phase',
                    'wellness',
                    'comments']]
            st.dataframe(df)
            st.data_editor(df)
        except:
            st.write('Ingen historikk her')
                            
                            

    with t2:
        with st.form(key="my_form"):
            start_date = st.date_input("start på fase")
            end_date = st.date_input("slutt på fase")
            phase = st.selectbox("fase", ["menstruasjonsfasen", "follikelfasen", "eggløsningsfasen", "lutealfasen"])
            wellness = st.slider("wellness", 1, 10, 1)
            comments = st.text_area("kommentarer")
            if st.form_submit_button("Lagre"):
                if db.add_history(user_info["id"], start_date, end_date, phase, wellness, comments):
                    st.success("Lagret")
                else:
                    st.error("Noe gikk galt ved lagring")
