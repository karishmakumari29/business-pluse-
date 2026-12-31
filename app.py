import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="BusinessPulse",layout="wide")
st.title("BusinessPulse | Business Health & Performance Intelligence")
st.caption("Educational prototype. Dataset is simulated and must not be represented as real company records.")
df=pd.read_csv("data.csv",parse_dates=["order_date"])
start,end=st.date_input("Select date range",(df.order_date.min().date(),df.order_date.max().date()))
d=df[(df.order_date.dt.date>=start)&(df.order_date.dt.date<=end)]
c1,c2,c3,c4=st.columns(4)
c1.metric("Orders",f"{len(d):,}")
c2.metric("Revenue",f"₹{d.revenue.sum():,.0f}")
c3.metric("Estimated profit",f"₹{d.estimated_profit.sum():,.0f}")
c4.metric("Customers",d.customer_id.nunique())
st.subheader("Revenue trend")
monthly=d.assign(month=d.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).revenue.sum()
st.plotly_chart(px.line(monthly,x="month",y="revenue",markers=True),use_container_width=True)
left,right=st.columns(2)
with left:
    st.subheader("Revenue by product")
    prod=d.groupby("product_name",as_index=False).revenue.sum().sort_values("revenue",ascending=False)
    st.plotly_chart(px.bar(prod,x="product_name",y="revenue"),use_container_width=True)
with right:
    st.subheader("Payment status")
    st.plotly_chart(px.pie(d,names="payment_status",title="Order records by payment status"),use_container_width=True)
st.subheader("Customer segments (simple RFM-style grouping)")
last=d.order_date.max()
cust=d.groupby("customer_id").agg(orders=("order_id","count"),spend=("revenue","sum"),last_order=("order_date","max")).reset_index()
cust["days_since_last_order"]=(last-cust.last_order).dt.days
cust["segment"]=cust.days_since_last_order.apply(lambda x:"Recent" if x<=60 else ("Needs attention" if x<=150 else "Inactive"))
st.dataframe(cust.sort_values("spend",ascending=False),use_container_width=True)
st.subheader("Unusual daily revenue")
daily=d.groupby(d.order_date.dt.date).revenue.sum().reset_index(name="revenue")
if len(daily)>2:
    threshold=daily.revenue.mean()+2*daily.revenue.std()
    st.dataframe(daily[daily.revenue>threshold],use_container_width=True)
st.info("Forecasting, invoice ageing and actual profitability require validated historical data and additional source tables. Product costs in this demo are simulated.")
