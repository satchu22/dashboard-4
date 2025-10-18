import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Website Traffic", layout="wide")
st.title("🌐 Website Traffic Dashboard")

df = pd.read_csv("data.csv")
df['date'] = pd.to_datetime(df['date'])

# Filters
device_sel = st.sidebar.multiselect("Device", sorted(df['device'].unique()), default=sorted(df['device'].unique()))
df = df[df['device'].isin(device_sel)]

# KPIs
total_sessions = int(df['sessions'].sum())
avg_bounce = df['bounce_rate'].mean()*100
c1,c2 = st.columns(2)
c1.metric("Total Sessions", f"{total_sessions:,}")
c2.metric("Average Bounce Rate", f"{avg_bounce:.1f}%")

# Sessions over time
daily = df.groupby('date', as_index=False)['sessions'].sum()
fig1 = px.area(daily, x='date', y='sessions', title='Sessions Over Time')
st.plotly_chart(fig1, use_container_width=True)

# Device mix
by_dev = df.groupby('device', as_index=False)['sessions'].sum()
fig2 = px.pie(by_dev, names='device', values='sessions', title='Sessions by Device')
st.plotly_chart(fig2, use_container_width=True)

# Top pages
top_pages = df.groupby('top_page', as_index=False)['sessions'].sum().sort_values('sessions', ascending=False).head(10)
fig3 = px.bar(top_pages, x='top_page', y='sessions', title='Top Pages by Sessions')
st.plotly_chart(fig3, use_container_width=True)

st.caption("Replace data.csv with real GA export (date, device, sessions, bounce_rate, top_page).")
