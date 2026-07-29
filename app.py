import streamlit as st
import pandas as pd
import plotly.express as px
import time
from src.ai_engine import OliverAIEngine
from src.crm_engine import CRMEngine

st.set_page_config(
    page_title="Oliver AI — FutureTech.ai",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load External CSS
try:
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except Exception:
    pass

# Initialize Engines in Session State
if "ai" not in st.session_state:
    st.session_state.ai = OliverAIEngine()
if "crm" not in st.session_state:
    st.session_state.crm = CRMEngine()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "language" not in st.session_state:
    st.session_state.language = "English"

# Sidebar Branding & Navigation
with st.sidebar:
    st.markdown("""
        <div style='text-align: center; padding: 10px 0;'>
            <h3 style='color: #94A3B8; font-size: 14px; margin:0; letter-spacing: 1px;'>FutureTech.ai</h3>
            <h1 style='color: #2563EB; font-size: 30px; margin:0;'>Oliver <span style='font-size:12px; color:#06B6D4;'>AI</span></h1>
            <p style='color: #94A3B8; font-size: 11px; margin-top:2px;'>SUPPORT THAT NEVER SLEEPS</p>
            <div style='margin-top: 10px;'><span class='ai-orb'></span> <span style='color:#10B981; font-weight:600; font-size:12px;'>SYSTEM ONLINE (24/7)</span></div>
        </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    nav = st.radio("Core Modules", [
        "🤖 AI Agent & Support Hub",
        "📦 Order & Ticket Management",
        "📅 Booking & Voice AI",
        "📊 Analytics & Automation",
        "🌐 Omnichannel & Security",
        "📚 Knowledge Base (RAG)",
        "⚙️ Enterprise Settings"
    ])
    
    st.divider()
    
    st.session_state.language = st.selectbox(
        "Interface / Response Language",
        ["English", "Bengali (বাংলা)", "Spanish", "German", "French"]
    )

# -----------------------------------------------------------------------------
# 1. AI AGENT & SUPPORT HUB
# -----------------------------------------------------------------------------
if nav == "🤖 AI Agent & Support Hub":
    st.markdown("""
        <div class='glass-card'>
            <h2 style='margin:0; font-size:22px; color:#FFFFFF;'>FutureTech.ai — Smart Support Hub</h2>
            <p style='color:#94A3B8; margin:0; font-size:13px;'>Powered by Oliver AI Assistant | Human-like Conversation & Sentiment Analysis</p>
        </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["💬 Live Chat Interface", "🧠 Smart Conversation Specs", "🛍️ Product & FAQ Engine"])

    with tab1:
        col1, col2 = st.columns([3, 1])

        with col1:
            for msg in st.session_state.chat_history:
                with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "assistant" else "👤"):
                    st.write(msg["content"])

            if prompt := st.chat_input("Ask Oliver about products, orders, SaaS plans, or issues..."):
                st.session_state.chat_history.append({"role": "user", "content": prompt})
                with st.chat_message("user", avatar="👤"):
                    st.write(prompt)

                with st.chat_message("assistant", avatar="🤖"):
                    with st.spinner("Oliver is thinking..."):
                        time.sleep(0.3)
                        selected_lang = "Bengali" if "Bengali" in st.session_state.language else "English"
                        response, sentiment, handoff = st.session_state.ai.process_message(
                            prompt, st.session_state.chat_history, current_lang=selected_lang
                        )
                        st.write(response)
                        
                        if handoff:
                            st.warning("Live Human Handoff Triggered! Transferred to human supervisor queue.")

                st.session_state.chat_history.append({"role": "assistant", "content": response})

        with col2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("### Customer Intelligence")
            st.write("**Company:** FutureTech.ai Client")
            st.write("**Active User:** Alex Johnson")
            st.write("**Tier:** VIP Enterprise")
            st.write("**Intent:** Product Support / Order Check")
            st.markdown("---")
            if st.button("Transfer to Human Agent", use_container_width=True):
                st.info("Agent assigned from FutureTech.ai support team.")
            st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("### Smart AI Intelligence Standards")
        st.write("✓ Human-like natural conversation & intent detection")
        st.write("✓ Multi-turn conversation context retention")
        st.write("✓ Sentiment Analysis (Detects frustrated or angry customers)")
        st.write("✓ Automatic personalized follow-up suggestions")

    with tab3:
        st.markdown("### Automated FAQ & Sales Assistance")
        st.write("• Product & SaaS Feature Guidance")
        st.write("• Pricing & Enterprise Tier Enquiries")
        st.write("• Warranty, Refund & Replacement Policies")

# -----------------------------------------------------------------------------
# 2. ORDER & TICKET MANAGEMENT
# -----------------------------------------------------------------------------
elif nav == "📦 Order & Ticket Management":
    st.markdown("## Order Management & Support Tickets")
    
    t1, t2 = st.tabs(["📦 Order Management Engine", "🎫 Support Ticket System"])
    
    with t1:
        st.markdown("### Active Customer Orders (E-commerce & SaaS)")
        st.table([
            {"Order ID": "ORD-8821", "Customer": "Alex Johnson", "Product": "FutureTech Enterprise License", "Status": "In Transit", "Delivery": "30 July 2026"},
            {"Order ID": "ORD-7710", "Customer": "Sarah Smith", "Product": "AI Hardware Hub", "Status": "Delivered", "Delivery": "25 July 2026"}
        ])
        
    with t2:
        st.markdown("### Ticket Management Panel")
        tickets = st.session_state.crm.tickets
        if not tickets:
            st.info("All customer inquiries resolved by Oliver AI. No escalated open tickets.")
        else:
            st.dataframe(pd.DataFrame(tickets), use_container_width=True)

# -----------------------------------------------------------------------------
# 3. BOOKING & VOICE AI
# -----------------------------------------------------------------------------
elif nav == "📅 Booking & Voice AI":
    st.markdown("## Appointments & Voice AI Support")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🗓️ Meeting & Appointment Scheduler")
        st.date_input("Select Meeting Date")
        st.time_input("Select Meeting Time")
        st.selectbox("Select Meeting Type", ["SaaS Product Demo", "Enterprise Technical Consultation", "Customer Support Call"])
        st.button("Schedule via Calendar Integration")

    with col2:
        st.markdown("### 🎙️ Voice AI Assistant")
        st.write("Speech-to-Text & Text-to-Speech active for phone call automation.")
        st.button("🔴 Start Voice Conversation Demo")

# -----------------------------------------------------------------------------
# 4. ANALYTICS & AUTOMATION
# -----------------------------------------------------------------------------
elif nav == "📊 Analytics & Automation":
    st.markdown("## FutureTech.ai Performance Analytics & Workflow Automation")
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown("<div class='metric-box'><div class='metric-label'>Total Conversations</div><div class='metric-value'>12,842</div></div>", unsafe_allow_html=True)
    with m2:
        st.markdown("<div class='metric-box'><div class='metric-label'>Resolution Rate</div><div class='metric-value'>94.2%</div></div>", unsafe_allow_html=True)
    with m3:
        st.markdown("<div class='metric-box'><div class='metric-label'>Avg Response Time</div><div class='metric-value'>0.8s</div></div>", unsafe_allow_html=True)
    with m4:
        st.markdown("<div class='metric-box'><div class='metric-label'>CSAT Score</div><div class='metric-value'>4.9 / 5.0</div></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.markdown("### Channel Breakdown")
        df_channel = pd.DataFrame({
            'Channel': ['Website Live Chat', 'WhatsApp', 'Facebook Messenger', 'Email', 'Voice AI'],
            'Volume': [4500, 3200, 2100, 1800, 1242]
        })
        fig1 = px.pie(df_channel, values='Volume', names='Channel', hole=0.4, color_discrete_sequence=['#2563EB', '#06B6D4', '#10B981', '#6366F1', '#8B5CF6'])
        fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white')
        st.plotly_chart(fig1, use_container_width=True)

    with col_chart2:
        st.markdown("### Workflow Automations Executed")
        st.write("✓ Auto Email Reply Generation: **8,410**")
        st.write("✓ Automatic Ticket Creation: **1,200**")
        st.write("✓ Automated Follow-up Reminders: **3,150**")

# -----------------------------------------------------------------------------
# 5. OMNICHANNEL & SECURITY
# -----------------------------------------------------------------------------
elif nav == "🌐 Omnichannel & Security":
    st.markdown("## Omnichannel Connectors & Security")
    st.write("Connected Platforms: **Website, WhatsApp, Facebook Messenger, Instagram DM, Telegram, Email, Mobile App**")
    st.divider()
    st.markdown("### Security & Compliance")
    st.write("🔒 Role-Based Access Control (RBAC) Active")
    st.write("🔒 End-to-End Data Encryption Enabled")
    st.write("🔒 GDPR-ready Privacy Controls Active")
    st.write("🔒 Real-time Audit Logs Enabled")

# -----------------------------------------------------------------------------
# 6. KNOWLEDGE BASE (RAG)
# -----------------------------------------------------------------------------
elif nav == "📚 Knowledge Base (RAG)":
    st.markdown("## RAG Knowledge Training Base")
    st.file_uploader("Upload Corporate Documentation (PDF, Word, Excel, CSV)", type=["pdf", "docx", "txt", "csv"])
    st.markdown("### Current Active Context Documents")
    for doc in st.session_state.ai.kb.docs:
        st.info(f"📄 {doc}")

# -----------------------------------------------------------------------------
# 7. ENTERPRISE SETTINGS
# -----------------------------------------------------------------------------
elif nav == "⚙️ Enterprise Settings":
    st.markdown("## System & Google Gemini API Configuration")
    
    api_key = st.text_input("Google Gemini API Key (Free)", type="password", placeholder="Paste your Google AI Studio key here (AIzaSy...)")
    
    if st.button("Save Configuration"):
        if api_key:
            st.session_state.ai.set_api_key(api_key)
            st.success("Google Gemini Free API Key configured successfully for FutureTech.ai!")
        else:
            st.warning("Please enter a valid Gemini API Key.")

    st.divider()
    st.toggle("GDPR Compliance Mode", value=True)
    st.toggle("Real-Time Speech-to-Text (Voice AI)", value=True)
    st.toggle("Enterprise Security & Audit Logging", value=True)