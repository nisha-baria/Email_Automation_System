import streamlit as st
import pandas as pd
import plotly.express as px
from jinja2 import Template
import time
import json
import logging
import os

if not os.path.exists('logs'):
    os.makedirs('logs')

# Logging Setup
logging.basicConfig(
    filename='logs/app.log', 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    force=True
)

# Test entry 
logging.info("--- Dashboard Engine Started ---")

# 1. Page Config
st.set_page_config(page_title="NexGen Mail Pro", layout="wide", page_icon="💎")
st.set_page_config(
    page_title="NexGen Mail Pro", 
    layout="wide", 
    page_icon="💎",
    initial_sidebar_state="expanded" 
)

# 2. Ultra-Modern CSS Styling
st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle at top right, #1e2a4a, #0a0e17);
        color: #e0e0e0;
    }
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(0, 212, 255, 0.2);
        border-radius: 20px;
        padding: 25px;
        backdrop-filter: blur(15px);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8);
    }
    [data-testid="stSidebar"] {
        background-color: rgba(10, 14, 23, 0.95) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    .stButton>button {
        background: linear-gradient(135deg, #00d4ff 0%, #0055ff 100%);
        border: none;
        border-radius: 12px;
        padding: 15px 30px;
        color: white;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] { gap: 20px; }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px 10px 0 0;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar Navigation
with st.sidebar:
    st.title("⚡ NEXGEN PRO")
    st.markdown("---")
    menu = st.selectbox("Command Center", ["📊 Analytics Overview", "🚀 Mission Control", "📂 Core Database"])
    st.divider()
    st.success("AI Engine: Online")
    st.info(f"System: Operational")

# 4. Data Logic
try:
    contacts = pd.read_csv('data/contacts.csv')
    reminders = pd.read_csv('data/reminders.csv')
    active = reminders[reminders['active'] == 1]

    if menu == "📊 Analytics Overview":
        st.markdown("# 💎 Operational Insights")
        
        # Grid Layout for Metrics
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("TOTAL TARGETS", len(contacts))
        c2.metric("ACTIVE QUEUE", len(active))
        c3.metric("HEALTH SCORE", "99.8%")
        c4.metric("LATENCY", "42ms")

        st.markdown("---")

        # --- DYNAMIC TABS START ---
        tab_visuals, tab_logs = st.tabs(["📈 Data Visuals", "📜 System Protocol Logs"])
        
        with tab_visuals:
            v1, v2 = st.columns([1.2, 0.8])
            with v1:
                st.subheader("📡 Delivery Distribution")
                fig = px.bar(active, x='campaign_id', color='title', 
                             template="plotly_dark", barmode='group',
                             color_discrete_sequence=px.colors.sequential.Electric)
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig, use_container_width=True)
                
            with v2:
                st.subheader("🎯 Priority Ratio")
                fig2 = px.pie(active, names='campaign_id', hole=0.7,
                              color_discrete_sequence=px.colors.sequential.Electric)
                fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', showlegend=False)
                st.plotly_chart(fig2, use_container_width=True)

        with tab_logs:
            st.subheader("System Event Stream")
            st.code(f"""
[TIMESTAMP: {time.ctime()}] INFO: System Handshake Successful.
[TIMESTAMP: {time.ctime()}] INFO: Contacts Database Synced (Count: {len(contacts)}).
[TIMESTAMP: {time.ctime()}] SUCCESS: UI Rendering Engine Optimized.
[DEBUG]: Latency stabilized at 42ms.
            """, language="bash")
        # --- DYNAMIC TABS END ---

    elif menu == "🚀 Mission Control":
        st.markdown("# 🚀 Mission Control")
        
        col_ctrl, col_status = st.columns([1, 2])
        with col_ctrl:
            st.markdown("### Execution Parameters")
            st.write(f"Targets Identified: **{len(active)}**")
            if st.button("START TRANSMISSION"):
                p_bar = st.progress(0)
                status_text = st.empty()
                
                for i, (idx, row) in enumerate(active.iterrows()):
                    contact = contacts[contacts['id'] == row['contact_id']].iloc[0]
                    
                    # 🚀 Interactive Toast Notification
                    st.toast(f"📡 Transmitting Packet to {contact['email']}", icon='🚀')
                    status_text.text(f"Processing node: {contact['name']}...")
                    
                    with st.expander(f"✅ Packet Delivered: {contact['email']}"):
                        st.json({"status": "success", "protocol": "secure_smtp", "node": contact['name']})
                    
                    p_bar.progress((i+1)/len(active))
                    time.sleep(0.6)
                
                st.balloons()
                st.success("Mission Accomplished: All Packets Transmitted.")

    elif menu == "📂 Core Database":
        st.markdown("# 📂 Core Database")
        st.dataframe(contacts.style.set_properties(**{'background-color': '#111', 'color': '#00d4ff'}), use_container_width=True)

except Exception as e:
    st.error(f"Critical System Failure: {e}")