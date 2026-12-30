import streamlit as st

def apply_custom_ui():
    st.markdown("""
    <style>
        @import url('https://googleapis.com');
        html, body, [class*="css"] { font-family: 'Sarabun', sans-serif; }
        .banner {
            background: linear-gradient(135deg, #0B5D3B 0%, #147A50 70%, #C59B27 100%);
            padding: 2rem; border-radius: 15px; color: white; margin-bottom: 1.5rem;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        .banner h1 { color: white !important; font-size: 1.65rem !important; margin-bottom: 0.5rem; }
        .banner p { color: #F0FDF4; font-size: 1.05rem; margin: 0; }
        .section-title {
            background-color: #E6F4EA; color: #0B5D3B; padding: 0.7rem 1.2rem;
            border-left: 6px solid #0B5D3B; border-radius: 8px; font-weight: 700;
            font-size: 1.15rem; margin-bottom: 1rem;
        }
        div.stButton > button:first-child {
            border-radius: 10px; padding: 0.75rem; font-size: 1.15rem; font-weight: 600;
            box-shadow: 0 4px 10px rgba(11, 93, 59, 0.25);
        }
    </style>
    """, unsafe_allow_html=True)

def show_banner():
    st.markdown("""
    <div class="banner">
        <h1>🎓 แบบสำรวจความต้องการของนักเรียนมัธยมศึกษาตอนปลายต่อการเลือกศึกษาต่อ</h1>
        <p>หลักสูตรศึกษาศาสตรบัณฑิต คณะศึกษาศาสตร์ มหาวิทยาลัยฟาฏอนี (ปีการศึกษา 2569)</p>
    </div>
    """, unsafe_allow_html=True)

def section_header(title):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
