import streamlit as st
import pandas as pd
import plotly.express as px
from survey_config import PART2_Q, PART5_Q

def show_dashboard(df):
    st.title("📊 แดชบอร์ดวิเคราะห์ความต้องการศึกษาต่อ (คณะศึกษาศาสตร์ ม.ฟาฏอนี)")
    if df.empty:
        st.warning("ยังไม่มีข้อมูลใน Google Sheets กรุณารอการตอบแบบสอบถามชุดแรกครับ")
        return

    st.sidebar.markdown("### 🔍 ตัวกรองข้อมูล")
    f_type = st.sidebar.multiselect("ประเภทสถานศึกษา", df["school_type"].unique(), default=df["school_type"].unique())
    f_prov = st.sidebar.multiselect("จังหวัด", df["province"].unique(), default=df["province"].unique())
    fdf = df[(df["school_type"].isin(f_type)) & (df["province"].isin(f_prov))]

    st.download_button("📥 ดาวน์โหลดข้อมูลทั้งหมด (CSV / Excel)", fdf.to_csv(index=False).encode('utf-8-sig'), "ftu_edu_survey_2569.csv", "text/csv")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("ผู้ตอบทั้งหมด (คน)", len(fdf))
    wc = len(fdf[fdf["want_to_study"] == "ต้องการ"])
    m2.metric("ต้องการเรียนต่อ", f"{wc} คน ({round(wc/len(fdf)*100, 1)}%)")
    uc = len(fdf[fdf["want_to_study"] == "ไม่แน่ใจ"])
    m3.metric("ไม่แน่ใจ", f"{uc} คน ({round(uc/len(fdf)*100, 1)}%)")
    m4.metric("เอกชนสอนศาสนา", f"{round(len(fdf[fdf['school_type']=='โรงเรียนเอกชนสอนศาสนา'])/len(fdf)*100, 1)}%")

    c1, c2 = st.columns(2)
    c1.plotly_chart(px.pie(fdf, names="want_to_study", title="ความต้องการศึกษาต่อคณะศึกษาศาสตร์", hole=0.4), use_container_width=True)
    c2.plotly_chart(px.pie(fdf, names="school_type", title="สัดส่วนประเภทสถานศึกษา", hole=0.4), use_container_width=True)

    t2, t3, t4, t5 = st.tabs([
        "📌 ตอนที่ 2: ปัจจัยเลือก ม.",
        "🎓 ตอนที่ 3: สาขาและค่าเทอม",
        "📣 ตอนที่ 4: การประชาสัมพันธ์",
        "🎯 ตอนที่ 5: ความคาดหวังหลักสูตร"
    ])

    with t2:
        st.subheader("ค่าเฉลี่ย (Mean) และส่วนเบี่ยงเบนมาตรฐาน (S.D.) ปัจจัยที่มีผลต่อการเลือกมหาวิทยาลัย")
        st.table(pd.DataFrame([{"ปัจจัย": v, "Mean": round(pd.to_numeric(fdf[k]).mean(), 2), "S.D.": round(pd.to_numeric(fdf[k]).std(), 2) if pd.notna(pd.to_numeric(fdf[k]).std()) else 0.0} for k, v in PART2_Q.items()]))

    with t3:
        int_df = fdf[fdf["want_to_study"] != "ไม่"]
        if int_df.empty:
            st.info("ยังไม่มีผู้ตอบที่เลือก 'ต้องการ' หรือ 'ไม่แน่ใจ'")
        else:
            mc = int_df["chosen_major"].value_counts().reset_index()
            mc.columns = ["สาขาวิชา", "จำนวนคน"]
            st.plotly_chart(px.bar(mc, x="จำนวนคน", y="สาขาวิชา", orientation="h", title="สาขาวิชาที่เลือกเข้าศึกษา (อันดับหลัก)", text_auto=True), use_container_width=True)

            tc = int_df["affordable_tuition"].value_counts().reset_index()
            tc.columns = ["ระดับค่าเทอม", "จำนวนคน"]
            st.plotly_chart(px.bar(tc, x="ระดับค่าเทอม", y="จำนวนคน", title="ความสามารถในการจ่ายค่าเล่าเรียนต่อภาคการศึกษา", text_auto=True), use_container_width=True)

    with t4:
        p4_1 = fdf["pr_info"].value_counts().reset_index()
        p4_1.columns = ["หัวข้อที่ต้องการทราบ", "จำนวนคน"]
        st.plotly_chart(px.bar(p4_1, x="จำนวนคน", y="หัวข้อที่ต้องการทราบ", orientation="h", title="ข้อมูลประชาสัมพันธ์ที่นักเรียนต้องการทราบมากที่สุด", text_auto=True), use_container_width=True)

        ch_series = fdf["pr_channels"].str.split(", ").explode()
        ch_df = ch_series[ch_series != "-"].value_counts().reset_index()
        ch_df.columns = ["ช่องทางประชาสัมพันธ์", "จำนวนครั้งที่เลือก"]
        st.plotly_chart(px.bar(ch_df, x="จำนวนครั้งที่เลือก", y="ช่องทางประชาสัมพันธ์", orientation="h", title="ช่องทางการประชาสัมพันธ์ที่ต้องการ (เลือกได้หลายข้อ)", text_auto=True), use_container_width=True)

    with t5:
        st.subheader("ค่าเฉลี่ย (Mean) และส่วนเบี่ยงเบนมาตรฐาน (S.D.) ความคาดหวังต่อหลักสูตร")
        st.table(pd.DataFrame([{"ความคาดหวัง": v, "Mean": round(pd.to_numeric(fdf[k]).mean(), 2), "S.D.": round(pd.to_numeric(fdf[k]).std(), 2) if pd.notna(pd.to_numeric(fdf[k]).std()) else 0.0} for k, v in PART5_Q.items()]))

        grp = st.selectbox("เปรียบเทียบค่าเฉลี่ยตอนที่ 5 จำแนกตาม:", ["school_type", "grade_level", "gender", "province", "gpax"])
        for k in PART5_Q.keys():
            fdf[k] = pd.to_numeric(fdf[k])
        gdf = fdf.groupby(grp)[list(PART5_Q.keys())].mean().reset_index().melt(id_vars=grp, value_vars=list(PART5_Q.keys()), var_name="ข้อ", value_name="ค่าเฉลี่ย")
        st.plotly_chart(px.bar(gdf, x="ข้อ", y="ค่าเฉลี่ย", color=grp, barmode="group", text_auto=".2f", range_y=[0, 5.5]), use_container_width=True)
