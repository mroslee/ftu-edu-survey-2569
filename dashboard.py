import streamlit as st
import pandas as pd
import plotly.express as px
from survey_config import PART2_Q, PART5_Q

def show_dashboard(df):
    st.title("📊 แดชบอร์ดวิเคราะห์ความต้องการศึกษาต่อ (คณะศึกษาศาสตร์ ม.ฟาฏอนี)")
    if df.empty:
        st.warning("ยังไม่มีข้อมูลใน Google Sheets กรุณาทดลองกรอกแบบสอบถามก่อนครับ")
        return

    f_type = st.sidebar.multiselect("ประเภทโรงเรียน", df["school_type"].unique(), default=df["school_type"].unique())
    f_prov = st.sidebar.multiselect("จังหวัด", df["province"].unique(), default=df["province"].unique())
    fdf = df[(df["school_type"].isin(f_type)) & (df["province"].isin(f_prov))]
    st.download_button("📥 ดาวน์โหลด Excel/CSV", fdf.to_csv(index=False).encode('utf-8-sig'), "ftu_survey.csv", "text/csv")

    m1, m2, m3 = st.columns(3)
    m1.metric("ผู้ตอบทั้งหมด (คน)", len(fdf))
    wc = len(fdf[fdf["want_to_study"] == "ต้องการ"])
    m2.metric("ต้องการเรียนต่อ", f"{wc} คน ({round(wc/len(fdf)*100, 1)}%)")
    m3.metric("เอกชนสอนศาสนา", f"{round(len(fdf[fdf['school_type']=='โรงเรียนเอกชนสอนศาสนา'])/len(fdf)*100, 1)}%")

    c1, c2 = st.columns(2)
    c1.plotly_chart(px.pie(fdf, names="want_to_study", title="ความต้องการศึกษาต่อ", hole=0.4), use_container_width=True)
    c2.plotly_chart(px.pie(fdf, names="school_type", title="ประเภทสถานศึกษา", hole=0.4), use_container_width=True)

    int_df = fdf[fdf["want_to_study"] != "ไม่"]
    if not int_df.empty:
        mc = int_df["chosen_major"].value_counts().reset_index()
        mc.columns = ["สาขาวิชา", "จำนวนคน"]
        st.plotly_chart(px.bar(mc, x="จำนวนคน", y="สาขาวิชา", orientation="h", title="แนวโน้มสาขาวิชาที่เลือกเข้าศึกษา", text_auto=True), use_container_width=True)

    t2, t5 = st.tabs(["📌 ตอนที่ 2: ปัจจัยเลือกมหาวิทยาลัย", "🎯 ตอนที่ 5: ความคาดหวังต่อหลักสูตร"])
    with t2:
        st.table(pd.DataFrame([{"ปัจจัย": v, "Mean": round(pd.to_numeric(fdf[k]).mean(), 2), "S.D.": round(pd.to_numeric(fdf[k]).std(), 2) if pd.notna(pd.to_numeric(fdf[k]).std()) else 0.0} for k, v in PART2_Q.items()]))
    with t5:
        st.table(pd.DataFrame([{"ความคาดหวัง": v, "Mean": round(pd.to_numeric(fdf[k]).mean(), 2), "S.D.": round(pd.to_numeric(fdf[k]).std(), 2) if pd.notna(pd.to_numeric(fdf[k]).std()) else 0.0} for k, v in PART5_Q.items()]))

    grp = st.selectbox("เปรียบเทียบค่าเฉลี่ยตอนที่ 5 จำแนกตาม:", ["school_type", "grade_level", "gender", "province", "gpax"])
    for k in PART5_Q.keys():
        fdf[k] = pd.to_numeric(fdf[k])
    gdf = fdf.groupby(grp)[list(PART5_Q.keys())].mean().reset_index().melt(id_vars=grp, value_vars=list(PART5_Q.keys()), var_name="ข้อ", value_name="ค่าเฉลี่ย")
    st.plotly_chart(px.bar(gdf, x="ข้อ", y="ค่าเฉลี่ย", color=grp, barmode="group", text_auto=".2f", range_y=[0, 5.5]), use_container_width=True)
