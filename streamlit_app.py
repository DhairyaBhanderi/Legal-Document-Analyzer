import streamlit as st
import requests
import time
import re

st.set_page_config(
    page_title="Legal Analyzer",
    layout="centered",
    page_icon="⚖️",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1000px;
    }
    .stRadio > div {
        gap: 3rem;
        justify-content: center;
    }
    .stButton > button {
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    h1 {
        margin-bottom: 0.5rem;
        text-align: center;
    }
    .stCaption {
        text-align: center;
    }
    hr {
        margin: 2rem 0;
    }
    .metric-row {
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

API = "http://localhost:8000"

def format_results(summary):
    """Format analysis results with clean card styling"""
    good_match = re.search(r'###\s*GOOD[\s\S]*?(?=###\s*RISK|$)', summary, re.IGNORECASE)
    risk_match = re.search(r'###\s*RISK[\s\S]*', summary, re.IGNORECASE)
    
    if good_match and risk_match:
        good_text = good_match.group(0).replace('### GOOD', '').replace('(Benefits/Rights)', '').strip()
        risk_text = risk_match.group(0).replace('### RISK', '').replace('(Obligations/Liabilities)', '').strip()
        
        tab1, tab2 = st.tabs(["✅ Benefits & Rights", "⚠️ Risks & Obligations"])
        
        with tab1:
            st.markdown(good_text)
        
        with tab2:
            st.markdown(risk_text)
    else:
        st.markdown(summary)

# Sidebar
with st.sidebar:
    st.markdown("## ⚖️ About")
    st.markdown("""
    Analyze legal documents and extract:
    - **Benefits**: User rights & protections
    - **Risks**: Obligations & liabilities
    """)
    
    st.divider()
    
    st.markdown("## 🛠️ Technology")
    st.markdown("""
    - **AI**: Google Gemini Pro
    - **Framework**: LangChain
    - **Backend**: FastAPI
    - **Frontend**: Streamlit
    """)
    
    st.divider()
    
    st.markdown("## 📊 Performance")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Avg Time", "~12s")
    with col2:
        st.metric("Max Size", "30K")

# Main header
st.markdown("# ⚖️ Legal Document Analyzer")
st.caption("AI-powered analysis of legal agreements and terms")
st.markdown("---")

# Mode selection
mode = st.radio("", ["📁 Upload File", "📝 Paste Text"], horizontal=True, label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)

# Upload mode
if mode == "📁 Upload File":
    file = st.file_uploader("Choose PDF or TXT file", type=["pdf", "txt"])
    
    if file:
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📄 Name", file.name.split('.')[0][:15])
        with col2:
            st.metric("💾 Size", f"{file.size/1024:.1f} KB")
        with col3:
            st.metric("📂 Type", file.type.split('/')[-1].upper())
        st.markdown("<br>", unsafe_allow_html=True)
    
    btn = st.button("🔍 Analyze Document", type="primary", use_container_width=True, disabled=not file)
    
    if btn and file:
        with st.spinner("⏳ Processing document..."):
            start = time.time()
            try:
                res = requests.post(
                    f"{API}/summarize/upload",
                    files={"file": (file.name, file.getvalue(), file.type)},
                    timeout=60
                )
                elapsed = time.time() - start
                
                if res.status_code == 200:
                    data = res.json()
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.success(f"✅ Analysis completed in {elapsed:.1f}s")
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    c1, c2, c3 = st.columns(3)
                    c1.metric("📊 Characters", f"{data['document_length']:,}")
                    c2.metric("📝 Words", f"{data['document_length']//5:,}")
                    c3.metric("⚡ Time", f"{elapsed:.1f}s")
                    
                    st.markdown("---")
                    
                    format_results(data['summary'])
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    col1, col2, col3 = st.columns([1, 1, 1])
                    with col2:
                        st.download_button(
                            "💾 Download Report",
                            data['summary'],
                            file_name=f"analysis_{file.name}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                else:
                    st.error(f"❌ Error: {res.json().get('detail', 'Unknown error')}")
            except requests.exceptions.Timeout:
                st.error("❌ Request timed out. Try a smaller document.")
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to API service. Ensure backend is running.")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Text mode
else:
    text = st.text_area(
        "Paste legal document text",
        height=400,
        placeholder="Paste your terms & conditions, privacy policy, or legal agreement here..."
    )
    
    if text:
        char_count = len(text)
        word_count = len(text.split())
        progress = min(char_count / 30000, 1.0)
        
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Characters", f"{char_count:,}")
        with col2:
            st.metric("📝 Words", f"{word_count:,}")
        with col3:
            st.metric("📈 Usage", f"{int(progress*100)}%")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if char_count > 30000:
            st.warning("⚠️ Document exceeds 30,000 character limit. Will be truncated.")
        elif char_count < 100:
            st.info("💡 Add more text for better analysis (minimum 100 characters)")
    
    btn = st.button(
        "🔍 Analyze Text",
        type="primary",
        use_container_width=True,
        disabled=not text or len(text) < 100
    )
    
    if btn and text:
        with st.spinner("⏳ Processing text..."):
            start = time.time()
            try:
                res = requests.post(
                    f"{API}/summarize/text",
                    json={"text": text},
                    timeout=60
                )
                elapsed = time.time() - start
                
                if res.status_code == 200:
                    data = res.json()
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.success(f"✅ Analysis completed in {elapsed:.1f}s")
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    c1, c2, c3 = st.columns(3)
                    c1.metric("📊 Characters", f"{data['document_length']:,}")
                    c2.metric("📝 Words", f"{data['document_length']//5:,}")
                    c3.metric("⚡ Time", f"{elapsed:.1f}s")
                    
                    st.markdown("---")
                    
                    format_results(data['summary'])
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    col1, col2, col3 = st.columns([1, 1, 1])
                    with col2:
                        st.download_button(
                            "💾 Download Report",
                            data['summary'],
                            file_name="analysis_report.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                else:
                    st.error(f"❌ Error: {res.json().get('detail', 'Unknown error')}")
            except requests.exceptions.Timeout:
                st.error("❌ Request timed out. Try a shorter text.")
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to API service. Ensure backend is running.")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

