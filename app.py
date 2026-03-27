import streamlit as st
import language_tool_python

# --- 1. การตั้งค่าหน้าเว็บและดีไซน์ (Black & Gold Theme) ---
st.set_page_config(
    page_title="AI Grammar Checker", 
    page_icon="📝",
    layout="centered"
)

# ใช้ CSS เพื่อปรับจูนหน้าตาให้ดูพรีเมียมสไตล์ Netflix
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    h1 {
        color: #D4AF37 !important;
        text-align: center;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .stTextArea textarea {
        background-color: #1e1e1e !important;
        color: #ffffff !important;
        border: 1px solid #D4AF37 !important;
    }
    .stButton>button {
        width: 100%;
        background-color: #D4AF37 !important;
        color: #000000 !important;
        font-weight: bold;
        border-radius: 8px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #FFD700 !important;
        box-shadow: 0px 0px 10px #D4AF37;
    }
    .stExpander {
        background-color: #1e1e1e !important;
        border: 1px solid #333 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. ฟังก์ชันการทำงาน (Logic) ---

@st.cache_resource
def get_tool():
    # โหลดตัวตรวจภาษา (ต้องการ Java ในเครื่อง)
    return language_tool_python.LanguageTool('en-US')

try:
    tool = get_tool()
except Exception as e:
    st.error("❌ ไม่พบ Java หรือ Library มีปัญหา กรุณาติดตั้ง Java และ Restart โปรแกรม")
    st.stop()

# ฟังก์ชันช่วยดึงค่าจาก Object แบบปลอดภัย (ป้องกัน AttributeError)
def get_match_attr(match, primary, secondary, default_val):
    return getattr(match, primary, getattr(match, secondary, default_val))

# --- 3. ส่วนแสดงผล UI ---

st.markdown("<h1>📝 เว็ปแอพตรวจ Grammar</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #aaa;'>ยกระดับการเขียนภาษาอังกฤษของคุณให้เป๊ะด้วย AI</p>", unsafe_allow_html=True)

# ช่องกรอกข้อความ
text_input = st.text_area("กรอกข้อความภาษาอังกฤษที่นี่:", height=200, placeholder="ตัวอย่าง: He go to school everyday.")

if st.button("ตรวจสอบตอนนี้"):
    if not text_input.strip():
        st.warning("⚠️ โปรดระบุข้อความที่ต้องการตรวจ")
    else:
        with st.spinner('กำลังวิเคราะห์ไวยากรณ์...'):
            matches = tool.check(text_input)
            corrected_text = tool.correct(text_input)
        
        if len(matches) == 0:
            st.balloons()
            st.success("✅ ไม่พบข้อผิดพลาดด้านไวยากรณ์! ยอดเยี่ยมมาก")
        else:
            st.markdown("### ✨ ข้อความที่แก้ไขแล้ว:")
            st.success(corrected_text)
            
            st.divider()
            st.markdown(f"🔍 **พบจุดที่ควรแก้ไข {len(matches)} ตำแหน่ง:**")

            # แสดงรายละเอียดแต่ละจุด
            for i, match in enumerate(matches):
                # ดึงชื่อกฎและระยะความยาวคำผิดแบบปลอดภัย
                rule_name = get_match_attr(match, 'ruleId', 'rule_id', 'Grammar Rule')
                error_len = get_match_attr(match, 'length', 'errorLength', 1)
                
                with st.expander(f"จุดที่ {i+1}: {rule_name}"):
                    st.write(f"**คำแนะนำ:** {match.message}")
                    
                    # ไฮไลท์คำที่ผิด
                    start = match.offset
                    end = match.offset + error_len
                    wrong_word = text_input[start:end]
                    
                    st.write(f"**คำที่ผิด:** :red[{wrong_word}]")
                    
                    if match.replacements:
                        suggestions = ", ".join(match.replacements[:3])
                        st.write(f"**ควรเปลี่ยนเป็น:** :green[{suggestions}]")

# --- 4. ส่วนท้าย ---
st.markdown("<br><hr><center><small>Powered by Streamlit & LanguageTool</small></center>", unsafe_allow_html=True)