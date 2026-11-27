

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title = 'DashVacina', layout = 'wide')

df = pd.read_csv('vacinacao_corrigido.csv')

st.title('DashVACINA: Um painel de informações com os dados de Vacinação')


df.info() #letra A

df['location'].unique() #letra B

df['date'] = pd.to_datetime(df['date'])

#letra A
fig1 = px.line(df, x='date', y = 'total_vaccinations',
               color = 'location',
               title = 'Total de Pessoas vacinadas por País')
fig1.update_layout(xaxis_title = 'Data', yaxis_title = 'Total de pessoas vacinadas')
fig1.show()

#Letra B
filtro = df.query('location == "BRAZIL" or location == "INDIA" or location == "UNITED STATES"')

fig2 = px.pie(filtro, values = 'people_fully_vaccinated', names = 'location', title = 'Comparação - BRA x IND x USA')
fig2.show()

st.plotly_chart(fig1, use_container_width = True)
st.plotly_chart(fig2, use_container_width = True)
