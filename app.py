import streamlit as st
import pandas as pd
from streamlit_gsheets import GSheetsConnection
from survey_config import *
from dashboard import show_dashboard
from style import apply_custom_ui, show_banner, section_header

st.set_page_config(page_title="แบบสำรวจคณะศึกษาศาสตร์ ม.ฟาฏอนี", page_icon="🎓", layout="wide")
apply_custom_ui()

LIKERT = {5: "5 (มากที่สุด)", 4: "4 (มาก)", 3: "3 (ปานกลาง)", 2: "2 (น้อย)", 1: "1 (น้อยที่สุด)"}
conn = st.connection("gsheets", type=GSheetsConnection)

def load_data():
    try:
        return conn.read(ttl=0).dropna(how="all")
    except Exception:
        return pd.DataFrame()

def save_data(row):
    updated_df = pd.concat([load_data(), pd.DataFrame([row])], ignore_index=True).fillna("-")
    conn.update(data=updated_df)

with st.sidebar:
    st.markdown("### 🔐 สำหรับผู้วิจัย")
    pwd = st.text_input("รหัสผ่าน", type="password", placeholder="เฉพาะเจ้าหน้าที่", key="admin_pwd")
    page = st.radio("เลือกหน้า:", ["📝 แบบสอบถาม", "📊 แดชบอร์ดสถิติ"], key="nav_menu") if pwd == st.secrets["admin_password"] else "📝 แบบสอบถาม"



if page == "📝 แบบสอบถาม":
    show_banner()
    with st.expander("📖 คำชี้แจงแบบสำรวจ (คลิกเพื่อย่อ/ขยาย)", expanded=True):
        st.write("คณะศึกษาศาสตร์ มหาวิทยาลัยฟาฏอนี มีความประสงค์จะรวบรวมข้อมูลในการปรับปรุงหลักสูตรเดิมที่มีอยู่และพัฒนาหลักสูตรใหม่ เพื่อสนองตอบนโยบายด้านการผลิตครูของประเทศและความต้องการบุคลากรทางการศึกษาในภาครัฐและเอกชน จึงใคร่ขอความอนุเคราะห์จากท่านในการตอบแบบสำรวจตามความเป็นจริง")

    with st.container(border=True):
        section_header("ตอนที่ 1 ข้อมูลส่วนบุคคล")
        c1, c2 = st.columns(2)
        with c1:
            gender = st.radio("1. เพศ", ["ชาย", "หญิง"], horizontal=True, key="p1_gender")
            age = st.number_input("2. อายุ (ปี)", 12, 25, 17, key="p1_age")
            grade = st.radio("3. ปีการศึกษา 2569 ศึกษาอยู่ระดับใด", ["มัธยมศึกษาปีที่ 4", "มัธยมศึกษาปีที่ 5", "มัธยมศึกษาปีที่ 6"], key="p1_grade")
            plan_o = st.selectbox("4. แผนการเรียน", ["แผนวิทย์-คณิต", "แผนศิลป์-คำนวณ", "แผนศิลป์-ภาษา", "อื่นๆ"], key="p1_plan")
            plan = st.text_input("ระบุแผนการเรียน:", key="p1_plan_oth") if plan_o == "อื่นๆ" else plan_o
            school = st.text_input("5. ชื่อสถานศึกษา *", placeholder="พิมพ์ชื่อโรงเรียนของท่าน...", key="p1_school")
            stype = st.selectbox("6. ประเภทสถานศึกษา", ["โรงเรียนรัฐ", "โรงเรียนเอกชนสอนศาสนา", "โรงเรียนเอกชนสามัญ"], key="p1_stype")
        with c2:
            prov_o = st.selectbox("7. จังหวัดของสถานศึกษา", ["ยะลา", "ปัตตานี", "นราธิวาส", "สงขลา", "สตูล", "อื่น ๆ"], key="p1_prov")
            prov = st.text_input("ระบุจังหวัด:", key="p1_prov_oth") if prov_o == "อื่น ๆ" else prov_o
            gpax = st.selectbox("8. เกรดเฉลี่ยรวม ณ ปัจจุบัน", ["น้อยกว่า 2.00", "2.00-2.49", "2.50-2.99", "3.00-3.49", "ตั้งแต่ 3.50 ขึ้นไป"], key="p1_gpax")
            f_occ = st.selectbox("9. อาชีพของบิดา", OCC_LIST, key="p1_focc")
            m_occ = st.selectbox("10. อาชีพของมารดา", OCC_LIST, key="p1_mocc")
            income = st.selectbox("11. รายได้บิดามารดารวมกันต่อเดือน", INCOME_LIST, key="p1_income")
            pay_o = st.selectbox("12. ผู้รับผิดชอบค่าเล่าเรียน", ["บิดา,มารดา", "บิดาเท่านั้น", "มารดาเท่านั้น", "ญาติ", "กู้ยืมทางการศึกษา", "อื่นๆ"], key="p1_pay")
            payer = st.text_input("ระบุผู้รับผิดชอบ:", key="p1_pay_oth") if pay_o == "อื่นๆ" else pay_o

    with st.container(border=True):
        section_header("ตอนที่ 2 ปัจจัยที่มีผลต่อการเลือกมหาวิทยาลัย")
        p2_ans = {k: st.radio(v, [5, 4, 3, 2, 1], format_func=lambda x: LIKERT[x], horizontal=True, index=None, key=k) for k, v in PART2_Q.items()}

    with st.container(border=True):
        section_header("ตอนที่ 3 ความต้องการเลือกเรียนต่อคณะศึกษาศาสตร์ มหาวิทยาลัยฟาฏอนี")
        want = st.radio("1) ท่านต้องการศึกษาต่อในคณะศึกษาศาสตร์ มหาวิทยาลัยฟาฏอนี หรือไม่ *", ["ไม่", "ต้องการ", "ไม่แน่ใจ"], horizontal=True, index=None, key="p3_want")
        st.caption("หมายเหตุ: หากท่านตอบ 'ไม่' ไม่ต้องตอบตั้งแต่ข้อ 2) เป็นต้นไป (ขอบคุณมาก) และหากท่านตอบว่า 'ต้องการ' ให้ท่านตอบข้อ 2 เป็นต้นไป")

        unsure = st.text_input("เพราะเหตุใด (ระบุ):", key="p3_unsure") if want == "ไม่แน่ใจ" else "-"
        major, r_str, c_str, f_str, tuition, top3_str = "-", "-", "-", "-", "-", "-"
        if want == "ไม่":
            st.success("✅ ระบบข้ามข้อ 2) - 7) ให้อัตโนมัติ สามารถเลื่อนไปตอบตอนที่ 4 และตอนที่ 5 ด้านล่างได้เลยครับ")
        elif want in ["ต้องการ", "ไม่แน่ใจ"]:
            major = st.selectbox("2) สาขาวิชาที่ท่านจะเลือกเข้าศึกษาในคณะศึกษาศาสตร์ มหาวิทยาลัยฟาฏอนี คือ", MAJORS, key="p3_major")
            r_l = st.multiselect("3) เหตุผลที่เลือกศึกษาต่อ (ตอบได้มากกว่า 1 ข้อ)", REASONS_LIST, key="p3_reasons")
            r_oth = st.text_input("ระบุเหตุผลอื่นๆ:", key="p3_r_oth") if "อื่น ๆ" in r_l else ""
            r_str = ", ".join([x for x in r_l if x != "อื่น ๆ"] + ([f"อื่นๆ: {r_oth}"] if r_oth else [])) or "-"

            c_l = st.multiselect("4) จบแล้วสามารถนำไปใช้ประโยชน์ในการประกอบอาชีพ/ตำแหน่งใดบ้าง (ตอบได้มากกว่า 1 ข้อ)", CAREERS_LIST, key="p3_careers")
            c_oth = st.text_input("ระบุอาชีพอื่นๆ:", key="p3_c_oth") if "อื่น ๆ" in c_l else ""
            c_str = ", ".join([x for x in c_l if x != "อื่น ๆ"] + ([f"อื่นๆ: {c_oth}"] if c_oth else [])) or "-"

            f_l = st.multiselect("5) แหล่งค่าใช้จ่ายในการศึกษาต่อระดับปริญญาตรีของท่านได้จากแหล่งใดบ้าง (ตอบได้มากกว่า 1 ข้อ)", FUNDING_LIST, key="p3_funding")
            f_oth = st.text_input("ระบุแหล่งทุนอื่นๆ:", key="p3_f_oth") if "อื่น ๆ" in f_l else ""
            f_str = ", ".join([x for x in f_l if x != "อื่น ๆ"] + ([f"อื่นๆ: {f_oth}"] if f_oth else [])) or "-"

            tuition = st.selectbox("6) ค่าใช้จ่ายในการศึกษาที่ท่านคิดว่าสามารถจ่ายได้ต่อภาคการศึกษา (ค่าเทอม)", ["น้อยกว่า 10,000 บาท", "10,000 – 15,000 บาท", "15,000 – 20,000 บาท", "มากกว่า 20,000 บาท"], key="p3_tuition")
            top3_str = ", ".join(st.multiselect("7) ท่านมีความสนใจหรือมีความต้องการศึกษาในสาขาวิชาใด (เลือกได้สูงสุด 3 อันดับแรก)", MAJORS, max_selections=3, key="p3_top3")) or "-"

    with st.container(border=True):
        section_header("ตอนที่ 4 ความคิดเห็นด้านการประชาสัมพันธ์หลักสูตรศึกษาศาสตรบัณฑิต")
        pr_o = st.selectbox("1. หากจะมีการประชาสัมพันธ์หลักสูตร ท่านต้องการทราบข้อมูลเรื่องใดมากที่สุด (เลือก 1 ข้อ)", PR_INFO_LIST, key="p4_info")
        pr_info = st.text_input("ระบุข้อมูลที่ต้องการทราบอื่นๆ:", key="p4_info_oth") if "5. อื่น ๆ" in pr_o else pr_o
        pr_c = st.multiselect("2. ช่องทางการประชาสัมพันธ์หลักสูตรแบบใดบ้างที่ท่านต้องการ (เลือกได้มากกว่า 1 ข้อ)", PR_CH_LIST, key="p4_ch")
        pr_c_oth = st.text_input("ระบุช่องทางประชาสัมพันธ์อื่นๆ:", key="p4_ch_oth") if "6. อื่น ๆ" in pr_c else ""
        pr_ch = ", ".join([x for x in pr_c if x != "6. อื่น ๆ"] + ([f"อื่นๆ: {pr_c_oth}"] if pr_c_oth else [])) or "-"

    with st.container(border=True):
        section_header("ตอนที่ 5 ความคาดหวังต่อหลักสูตร")
        p5_ans = {k: st.radio(v, [5, 4, 3, 2, 1], format_func=lambda x: LIKERT[x], horizontal=True, index=None, key=k) for k, v in PART5_Q.items()}

    if st.button("✅ ส่งแบบสำรวจ", type="primary", use_container_width=True, key="btn_submit"):
        missing = []
        if not school.strip(): missing.append("ตอนที่ 1 ชื่อสถานศึกษา")
        if want is None: missing.append("ตอนที่ 3 ข้อ 1)")
        for k, v in p2_ans.items():
            if v is None: missing.append(f"ตอนที่ 2 ข้อ {k.split('_')[1]}")
        for k, v in p5_ans.items():
            if v is None: missing.append(f"ตอนที่ 5 ข้อ {k.split('_')[1]}")

        if missing:
            st.error(f"⚠️ กรุณากรอกข้อมูลให้ครบก่อนส่ง (ยังขาด: {', '.join(missing)})")
        else:
            with st.spinner("กำลังบันทึกข้อมูลลง Google Sheets กรุณารอสักครู่..."):
                rec = {"gender": gender, "age": age, "grade_level": grade, "study_plan": plan, "school_name": school, "school_type": stype, "province": prov, "gpax": gpax, "father_occ": f_occ, "mother_occ": m_occ, "family_income": income, "tuition_payer": payer, "want_to_study": want, "unsure_reason": unsure, "chosen_major": major, "reasons": r_str, "careers": c_str, "funding": f_str, "affordable_tuition": tuition, "top3_majors": top3_str, "pr_info": pr_info, "pr_channels": pr_ch}
                rec.update(p2_ans); rec.update(p5_ans)
                save_data(rec)
            st.success("🎉 บันทึกข้อมูลเรียบร้อยแล้ว คณะศึกษาศาสตร์ มหาวิทยาลัยฟาฏอนี ขอขอบคุณในความอนุเคราะห์ครับ!")
            st.balloons()

elif page == "📊 แดชบอร์ดสถิติ":
    show_dashboard(load_data())
