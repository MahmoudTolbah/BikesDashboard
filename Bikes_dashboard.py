
# Import Helper Libraries 
import streamlit as st
import pandas as pd 
import plotly.express as px 
st.set_page_config(layout='wide')

data = pd.read_csv('Bikes_Data.csv')

st.title('Bikes Profit Analysis')

seasons = st.sidebar.multiselect('Filter By Season' , options=data['season'].unique())

seasons = data['season'].unique() if seasons == [] else seasons

df = data[data['season'].isin(seasons)]

col1 , col2 , col3 , col4 = st.columns(4)

col1.metric('Total Profit ',f'{int(df["Profit"].sum()):,} ')
col2.metric('Total Rentals' ,f'{df["rented_bikes_count"].sum():,} ')
col3.metric('Total Registered ',f'{df["registered"].sum():,} ')
col4.metric('Total Casual ',f'{df["casual"].sum():,} ')


st.subheader('Trend Over Time')

col5 , col6 = st.columns(2)


with col5 :

    st.plotly_chart(  px.histogram(data_frame=df , x = df['year'].astype(str) , y = 'Profit' , text_auto=True ) , key = 1  )
    pvt_month = df.groupby(['month'])['Profit'].sum().reset_index()
    st.plotly_chart(px.line(data_frame=pvt_month , x = 'month' , y = 'Profit' , text='Profit'))



with col6 :


    st.plotly_chart(px.pie(data_frame=df , names='quarter' , values='Profit' , hole = 0.4))
    st.plotly_chart(px.histogram(data_frame=df , x = 'day_name' , y = 'Profit' , text_auto=True , color = 'day_period' ))



st.subheader('Profit Trend')
pvt_month_year = df.groupby(['year' , 'month'])['Profit'].sum().reset_index()
pvt_month_year['year-month'] = pvt_month_year['year'].astype(str) + '-' + pvt_month_year['month'].astype(str)
st.plotly_chart(px.line(data_frame=pvt_month_year , x = 'year-month' , y = 'Profit' ,text='Profit'))

