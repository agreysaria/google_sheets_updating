import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd


#Display the title
st.title("Marejesho ya pikipiki", anchor=False)


#Establish the connection to gsheet
conn = st.connection("gsheets", type=GSheetsConnection)
data = conn.read(worksheet="Sheet1", usecols=list(range(6)), ttl=5)

if "show_form" not in st.session_state:
    st.session_state.show_form = False

if st.button("NIMEPOKEA", use_container_width=True):
    st.session_state.show_form = True

#Create a button
if st.session_state.show_form:
    with st.form(key="marejesho"):
        money = st.number_input(label = "Kiasi nilichopokea", min_value=0, value=0, step=500)
        date = st.date_input(label= "Tarehe ya kupokea")

        submit_button = st.form_submit_button(label = "Jaza kwenye chati")

        if submit_button:
            if money == "":
                st.warning("***Umesahau kujaza***")
            else:
                current_data = []
                current_data = conn.read(worksheet="Sheet1")
                filled_data = pd.DataFrame(
                    [
                        {
                            "Date": date,
                            "Hela niliyopokea": money,
                            "Hela niliyotarajia": 12000,
                            "Tofauti (Niliyopokea vs Niliyotarajia)": money - 12000,
                            "Comment": "Nimepokea "+str(money),

                        }
                    ]
                )
                updated_df = pd.concat([current_data, filled_data], ignore_index=True)
                conn.update(worksheet="Sheet1", data=updated_df)
                st.write("Umejaza kikamilifu")
                st.rerun()



