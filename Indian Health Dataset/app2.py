import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Indian Healthcare Dashboard",
    page_icon="🏥",
    layout="wide"
)

from pathlib import Path

file_path = Path(__file__).parent / "indian_diseases_dataset.csv"
df = pd.read_csv(file_path)
# ---------------- CSS ---------------- #

st.markdown("""
<style>


/* ---------- PADDING ---------- */

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:4rem;
    padding-right:4rem;
}
/* ---------- FONT ---------- */
html, body, [class*="css"]{
    font-family:'Segoe UI',sans-serif;
}

/* ---------- REMOVE STREAMLIT ---------- */
#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

/* ---------- PLOTS ---------- */
div[data-testid="stPyplot"]{
background:black;
padding:15px;
border-radius:15px;
box-shadow:0px 3px 10px rgba(0,0,0,0.08);
}
div[data-testid="stPlotlyChart"]{
background:black;
padding:15px;
border-radius:15px;
box-shadow:0px 3px 10px rgba(0,0,0,0.08);
}
/* ---------- DATAFRAMES ---------- */
div[data-testid="stDataFrame"]{
background:black;
padding:10px;
border-radius:15px;
}
/* ---------- HEADINGS ---------- */
h1{
color:#5B4B8A;
}
h2{
color:#5B4B8A;
}
h3{
color:#6B7280;
}
</style>
""", unsafe_allow_html=True)
# ---------------- TITLE ---------------- #
st.markdown("""
<h1 style='
text-align:center;
font-size:46px;
color:#5B4B8A;
margin-bottom:0px;'>
🏥 Indian Healthcare Analytics Dashboard
</h1>
<p style='
text-align:center;
color:gray;
font-size:18px;
margin-top:0px;'>
Healthcare Trends • Urban vs Rural Analysis • Disease Insights
</p>
""", unsafe_allow_html=True)
st.divider()
# ==========================
# DESCRIPTIVE STATISTICS
# ==========================
st.markdown("""
<h2 style="
background:#FADADD;
padding:12px;
border-radius:12px;
text-align:center;
color:#5B4B8A;">
📋 Range of Data Collected
</h2>
""", unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("Gender Count")
    st.write("👨 Male :", (df["gender"]=="Male").sum())
    st.write("👩 Female :", (df["gender"]=="Female").sum())
    st.write("🧑 Other :", (df["gender"]=="Other").sum())
with col2:
    st.subheader("Urban-Rural Percentage")
    st.write(
        "🏙️ Urban:",
        f"{((df['urban_rural']=='Urban').sum()/len(df))*100:.2f}%"
    )
    st.write(
        "🌾 Rural:",
        f"{((df['urban_rural']=='Rural').sum()/len(df))*100:.2f}%"
    )
    st.write(
        "🏘️ Semi Urban:",
        f"{((df['urban_rural']=='Semi-Urban').sum()/len(df))*100:.2f}%"
    )
with col3:
    st.subheader("Age Range")
    st.write("Range :", df["age"].max()-df["age"].min())
    st.write("Minimum :", df["age"].min())
    st.write("Maximum :", df["age"].max())
st.divider()
st.markdown("""
<h2 style="
background:#FFEFD5;
padding:12px;
border-radius:12px;
text-align:center;
color:#5B4B8A;">
📊 Data Analysis
</h2>
""", unsafe_allow_html=True)

col4,col5,col6=st.columns(3)

with col4:
    st.subheader("Top 10 Diseases")
    diseases=df["disease_name"].value_counts().head(10)
    fig,ax=plt.subplots(figsize=(12,6))
    ax.bar(diseases.index,diseases.values,color="#F4A6C1")
    ax.set_xlabel("Disease")
    ax.set_ylabel("Number of Patients")
    ax.set_title("Top 10 Diseases")
    plt.xticks(rotation=45,ha="right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y",alpha=0.3)
    st.pyplot(fig)

with col5:
    st.subheader("State-wise Deaths")
    deaths = df[df["death_flag"] == 1]["state"].value_counts()
    fig, ax = plt.subplots(figsize=(8,6))
    ax.barh(deaths.index, deaths.values)
    st.pyplot(fig)


with col6:
    st.subheader("Monthly Cases")
    month_order = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    cases = df["month"].value_counts().reindex(month_order)
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(cases.index, cases.values, marker="o")
    plt.xticks(rotation=45)
    st.pyplot(fig)

st.info("""
**Inferences:**  
• Leptospirosis was the most commonly observed disease.  
• The highest number of deaths were recorded in Uttar Pradesh.  
• The number of cases decreased until March (the lowest point of the year), increased until August (the highest point of the year), and then declined again towards December.
""")
st.divider()


col7,col8,col9=st.columns(3)

with col7:
    st.subheader("Urban-Rural vs Disease Category")
    cross_tab=pd.crosstab(df["urban_rural"],df["disease_category"])
    fig,ax=plt.subplots(figsize=(10,6))
    cross_tab.plot(kind="bar",ax=ax,colormap="Pastel1")
    ax.set_xlabel("Area")
    ax.set_ylabel("Patients")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y",alpha=0.3)
    plt.xticks(rotation=0)
    st.pyplot(fig)

with col8:
    st.subheader("Hospital Type vs Deaths")
    cross=pd.crosstab(df["hospital_type"],df["death_flag"],normalize="index")[1]*100
    fig,ax=plt.subplots(figsize=(12,6))
    cross.plot(kind="bar",ax=ax,colormap="Set2")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(fig)

with col9:
    st.subheader("Treatment Cost vs Hospital Type")
    avg_cost = df.groupby("hospital_type")["treatment_cost_inr"].mean()
    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(avg_cost.index, avg_cost.values)
    plt.xticks(rotation=20)
    st.pyplot(fig)

st.info("""
**Inferences:**  
• Most common disease category: Non-Communicable Diseases.  
• Most deaths were observed in AIIMS/Apex Institutions.  
• Costliest hospital type: Private Hospitals.
""")
st.divider()
col10,col11,col12=st.columns(3)

with col10:
    st.subheader("Season vs Death Rate")
    cross=pd.crosstab(df["season"],df["death_flag"],normalize="index")[[1]]*100
    fig,ax=plt.subplots(figsize=(8,5))
    ax.bar(cross.index,cross[1],color="#A8DADC")
    ax.set_xlabel("Season")
    ax.set_ylabel("Death Rate (%)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y",alpha=0.3)
    st.pyplot(fig)

with col11:
    st.subheader("Correlation Heatmap")
    numeric_df=df.select_dtypes(include=["number"])
    corr_matrix=numeric_df.corr()
    fig,ax=plt.subplots(figsize=(8,6))
    sns.heatmap(corr_matrix,annot=True,cmap="RdPu",fmt=".2f",linewidths=0.5,ax=ax)
    st.pyplot(fig)

with col12:
    st.subheader("Outcome Distribution")
    outcome=df["outcome"].value_counts()
    fig,ax=plt.subplots(figsize=(7,7))
    ax.pie(outcome.values,labels=outcome.index,autopct="%1.1f%%",startangle=90,colors=sns.color_palette("Pastel2"))
    ax.set_title("Patient Outcomes")
    st.pyplot(fig)


st.info("""
**Inferences:**  
• Most deaths were seen during the Winter season.  
• No visible correlation was observed among the numerical variables.  
• High recovery rate.
""")

st.divider()

col13,col14,col15=st.columns(3)

with col13:
    st.subheader("Severity vs Outcome")
    cross = pd.crosstab(df["severity"], df["outcome"])
    fig, ax = plt.subplots(figsize=(8,5))
    cross.plot(kind="bar", ax=ax)
    plt.xticks(rotation=0)
    st.pyplot(fig)

with col14:
    st.subheader("Commorbidity vs Deaths")
    death_comorbidity = (
        df[df["death_flag"] == 1]["comorbidity"]
        .fillna("None")
        .value_counts()
    )
    fig, ax = plt.subplots(figsize=(7,7))
    ax.pie(death_comorbidity.values,
        labels=death_comorbidity.index,
        autopct="%1.1f%%",
        startangle=90)
    st.pyplot(fig)

with col15:
    st.subheader("Severity vs Follow-Up Required")
    cross = pd.crosstab(df["severity"],df["follow_up_required"],normalize="index") * 100
    fig,ax=plt.subplots(figsize=(10,6))
    cross.plot(kind="bar", ax=ax, colormap="Set2" )
    st.pyplot(fig)


st.info("""
**Inferences:**  
• Mild and Moderate outcomes have almost no Recovering cases but a small number of deaths.  
• Among the patients who died, 72% had comorbidities.  
• Severe patients needed more recovery time.
""")
st.divider()
st.markdown("""
<h2 style="background:#E8F6F3;padding:12px;border-radius:12px;text-align:center;color:#5B4B8A;">
📌 Dashboard Summary
</h2>
""",unsafe_allow_html=True)

st.info("""
• The dashboard provides demographic, disease, hospital and outcome analysis.
• Urban and rural healthcare indicators are compared using crosstabs.
• Disease prevalence, mortality and seasonal trends are visualized.
• Correlation analysis highlights relationships among numerical healthcare variables.
""")

st.markdown("---")

st.markdown("""
<p style='text-align:center;color:gray;font-size:14px;'>
Developed using ❤️ Python • Pandas • Matplotlib • Seaborn • Plotly • Streamlit
</p>
""",unsafe_allow_html=True)