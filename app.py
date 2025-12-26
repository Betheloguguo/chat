import streamlit as st
from Database.crud import Get_details
from datetime import date

if "submitted" not in st.session_state:
    st.session_state.submitted = False

st.header('ABC :blue[Hospital]', divider='grey')
st.subheader('Book Appointment')

min_date = date(1900, 1, 1)

with st.form(key = 'User Info', clear_on_submit=True):

    first_name = st.text_input('First Name', placeholder='Full Name')
    last_name = st.text_input('Last Name', placeholder='Last Name')
    phone_number = st.number_input('Phone Number', value=None, step=1 ,placeholder='Enter Phone Number')

    dob = st.date_input('Date of Birth', min_value= min_date)
    age = date.today() - dob
    age = int(age.days/365)

    submit_button = st.form_submit_button('Submit')


print(first_name)
print(last_name)
print(dob)
print(phone_number)


if submit_button and st.session_state.submitted:
    if all([first_name, last_name, age, phone_number]):
        user = Get_details(first_name, last_name, age, phone_number)
        st.session_state.submitted = True
        st.success(f'hey {first_name.capitalize()}, Welcome to ABC Hospital')
    else:
        st.error('Please Fill all the fields')
