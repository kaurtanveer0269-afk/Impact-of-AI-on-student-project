# ==============================
# Import Libraries
# ==============================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ==============================
# Page Configuration
# ==============================

st.set_page_config(
    page_title="AI Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# ==============================
# Load Dataset
# ==============================

df = pd.read_csv("ai_student_impact_dataset (1) (1) (1).csv")

# ==============================
# Sidebar
# ==============================

st.sidebar.title("🎓 AI Student Dashboard")

page = st.sidebar.radio(
    "",
    [
        "🏠 Home",
        "📂 Dataset Overview",
        "📊 Analytics"
    ]
)

# =========================================
# HOME PAGE
# =========================================

if page=="🏠 Home":

    st.title("Impact of AI on Student ")

    st.markdown("""This dashboard analyzes the impact of  AI on students'
academic performance using Exploratory Data Analysis (EDA).
""")

    st.divider()

    c1,c2,c3,c4=st.columns(4)

    c1.metric("👨‍🎓 Students",len(df))
    c2.metric("📑 Features",len(df.columns))
    c3.metric("🤖 Avg AI Hours",
              round(df["Weekly_GenAI_Hours"].mean(),2))
    c4.metric("🎓 Avg GPA",
              round(df["Post_Semester_GPA"].mean(),2))

    st.divider()

    left,right=st.columns([2,1])

    with left:

        st.subheader("Project Overview")

        st.write(""" AI is transforming education by helping students in
coding, research, report writing, summarization and learning.

This project analyzes both the positive and negative impact
of AI on academic performance using Python, Pandas,
Matplotlib, Seaborn and Streamlit.
""")

        st.subheader("Objectives")

        st.markdown("""
- Analyze AI usage among students

- Study academic performance

- Compare study habits

- Analyze burnout risk

- Evaluate skill retention

- Build an interactive dashboard
""")

    st.subheader("🛠️ Tools Used")

    st.success("""
    ### 🐍 Python
    Programming language used to build the complete data analysis and dashboard.

    ### 🐼 Pandas
    Used for data cleaning, filtering, manipulation, and analysis.

    ### 🔢 NumPy
    Used for numerical computations and mathematical operations.

    ### 📊 Matplotlib
    Used to create basic statistical charts in the Jupyter Notebook.

    ### 📈 Seaborn
    Used for advanced visualizations such as heatmaps, box plots, and scatter plots in the notebook.

    ### 🌐 Plotly
    Used to create interactive charts and visualizations in the Streamlit dashboard.

    ### 🎯 Streamlit
    Used to develop and deploy the interactive web dashboard for the project.
    """)
    # ==========================================
    # 🚀 Quick Actions
    # ==========================================

    st.markdown("## 🚀 Quick Actions")

    col1, col2, col3, col4 = st.columns(4)

    # ---------------- Download Dataset ----------------
    with col1:

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Dataset",
            data=csv,
            file_name="AI_Student_Impact_Dataset.csv",
            mime="text/csv",
            use_container_width=True
        )

    # ---------------- Preview Dataset ----------------
    with col2:

        if st.button("📄 Preview Dataset", use_container_width=True):

            st.subheader("Dataset Preview")

            st.dataframe(df.head(10), use_container_width=True)

    # ---------------- Dataset Statistics ----------------
    with col3:

        if st.button("📊 Dataset Statistics", use_container_width=True):

            c1, c2, c3 = st.columns(3)

            c1.metric("Rows", df.shape[0])
            c2.metric("Columns", df.shape[1])
            c3.metric("Numeric Columns", len(df.select_dtypes(include="number").columns))

            st.write("### Statistical Summary")

            st.dataframe(df.describe(), use_container_width=True)
            # Refresh
    with col4:

        if st.button("🔄 Refresh Dashboard", use_container_width=True):
            st.rerun()

    st.markdown("---")
        

        

# =========================================
# DATASET OVERVIEW
# =========================================

elif page=="📂 Dataset Overview":

    st.title("Dataset Overview")

    st.subheader("Dataset Shape")

    row,col=df.shape

    c1,c2,c3,c4=st.columns(4)

    c1.metric("Rows",row)

    c2.metric("Columns",col)
    c3.metric("Numeric Columns",len(df.select_dtypes(include=["number"]).columns))
    c4.metric("Categorical Columns",len(df.select_dtypes(exclude=["number"]).columns))

    col1,col2=st.columns(2)

    with col1:

        st.subheader("Missing Values")

        st.metric(
        "Total Missing Values",
        df.isnull().sum().sum()
        )

        if df.isnull().sum().sum() == 0:
            st.success("✅ No Missing Values Found")


    with col2:

        st.subheader("Duplicate Values")

        st.metric(
        "Duplicate Records",
        df.duplicated().sum()
        )

        if df.duplicated().sum() == 0:
            st.success("✅ No Duplicate Records Found")

    st.subheader("Data Types")

    st.dataframe(df.dtypes.astype(str))

    st.subheader("Statistical Summary")

    st.dataframe(df.describe())

    st.subheader("Dataset Preview")

    st.dataframe(df,use_container_width=True)


# =========================================
# EXPLORATORY DATA ANALYSIS
# =========================================

elif page=="📊 Analytics":

    st.title("📊 Exploratory Data Analysis (EDA)")

    st.write("""
Exploratory Data Analysis (EDA) is used to understand the
distribution, patterns and relationships between variables
through different visualizations.
""")
   # ==========================================
   # Sidebar Filters
   # ==========================================

    st.sidebar.header("🔍 Filters")

    major = st.sidebar.multiselect(
      "Major Category",
      options=df["Major_Category"].unique(),
      default=df["Major_Category"].unique()
    )

    burnout = st.sidebar.multiselect(
      "Burnout Risk Level",
      options=df["Burnout_Risk_Level"].unique(),
      default=df["Burnout_Risk_Level"].unique()
    )

    usecase = st.sidebar.multiselect(
      "Primary AI Use Case",
      options=df["Primary_Use_Case"].unique(),
      default=df["Primary_Use_Case"].unique()
    )
    
    policy = st.sidebar.multiselect(
        "Institutional Policy",
        options=df["Institutional_Policy"].unique(),
        default=df["Institutional_Policy"].unique()
    )

    prompt = st.sidebar.multiselect(
      "Prompt Engineering Skill",
      options=df["Prompt_Engineering_Skill"].unique(),
      default=df["Prompt_Engineering_Skill"].unique()
    )
    filtered_df = df[
      (df["Major_Category"].isin(major)) &
      (df["Burnout_Risk_Level"].isin(burnout)) &
      (df["Primary_Use_Case"].isin(usecase)) &
      (df["Prompt_Engineering_Skill"].isin(prompt)) & 
      (df["Institutional_Policy"].isin(policy))
    ]

    tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Distribution",
    "🎓 Academic Analysis",
    "🤖 AI Analysis",
    "🔥 Correlation"])
    with tab1:
        st.header("📈 Distribution Analysis")
        col1, col2 = st.columns(2)

        # ---------------- Chart 1 ----------------
        with col1:
            st.subheader("Weekly GenAI Hours")
            fig = px.histogram(filtered_df,x="Weekly_GenAI_Hours",nbins=20,color_discrete_sequence=["#4F46E5"],title="Distribution of Weekly GenAI Hours")
            st.plotly_chart(fig, use_container_width=True)

        # ---------------- Chart 2 ----------------
        with col2:
            st.subheader("Primary AI Use Case")
            usecase = (filtered_df["Primary_Use_Case"].value_counts().reset_index())
            usecase.columns = ["Primary_Use_Case", "Count"]
            fig = px.bar(usecase,x="Primary_Use_Case",y="Count",color="Primary_Use_Case",text_auto=True,title="Primary AI Use Case Distribution")
            st.plotly_chart(fig, use_container_width=True)
        col3, col4 = st.columns(2)
        # ---------------- Chart 3 ----------------
        with col3:
            st.subheader("Prompt Engineering Skill")
            prompt = (filtered_df["Prompt_Engineering_Skill"].value_counts().reset_index())
            prompt.columns = ["Prompt_Engineering_Skill", "Count"]
            fig = px.pie(prompt,names="Prompt_Engineering_Skill",values="Count",title="Prompt Engineering Skill Distribution")
            st.plotly_chart(fig, use_container_width=True)
        # ---------------- Chart 4 ----------------
        with col4:
            st.subheader("Burnout Risk Level")
            burnout = (filtered_df["Burnout_Risk_Level"].value_counts().reset_index())
            burnout.columns = ["Burnout_Risk_Level", "Count"]

            fig = px.bar(burnout,
            x="Burnout_Risk_Level",
            y="Count",
            color="Burnout_Risk_Level",
            text_auto=True,
            title="Burnout Risk Level Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)
    

            st.markdown("---")

            st.success("""### 📌 Distribution Insights

• Most students use AI for a limited number of hours each week.

• AI is mainly used for specific academic purposes.

• Prompt engineering skill levels vary among students.

• Burnout risk is not evenly distributed, indicating different stress levels across the dataset.
""")
            
    # ==========================================
    # TAB 2 : Academic Analysis
    # ==========================================

    with tab2:

        st.header("🎓 Academic Analysis")

        # ----------------------------------------------------------
        # Chart 1
        # ----------------------------------------------------------
        st.subheader("📈 Weekly GenAI Hours vs Post Semester GPA")

        fig = px.scatter(
        filtered_df,
        x="Weekly_GenAI_Hours",
        y="Post_Semester_GPA",
        color="Major_Category",
        hover_data=[
        "Traditional_Study_Hours",
        "Primary_Use_Case",
        "Prompt_Engineering_Skill"
        ],
        title="Weekly GenAI Hours vs Post Semester GPA"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("Observation: Balanced AI usage is associated with better academic performance.")

        st.markdown("---")

        # ----------------------------------------------------------
        # Chart 2
        # ----------------------------------------------------------
        st.subheader("📈 Traditional Study Hours vs Post Semester GPA")

        fig = px.scatter(
        filtered_df,
        x="Traditional_Study_Hours",
        y="Post_Semester_GPA",
        color="Major_Category",
        hover_data=[
        "Weekly_GenAI_Hours",
        "Primary_Use_Case",
        "Prompt_Engineering_Skill"
        ],
        title="Traditional Study Hours vs Post Semester GPA",
        color_discrete_sequence=px.colors.qualitative.Set2
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("Observation: Students with consistent traditional study hours generally maintain a stable GPA.")

        st.markdown("---")

        # ----------------------------------------------------------
        # Chart 3
        # ----------------------------------------------------------
        st.subheader("📊 Average Post Semester GPA by Major Category")

        major_gpa = filtered_df.groupby(
        "Major_Category",
        as_index=False
        )["Post_Semester_GPA"].mean()

        fig = px.bar(
        major_gpa,
        x="Major_Category",
        y="Post_Semester_GPA",
        color="Major_Category",
        text_auto=".2f",
        title="Average Post Semester GPA by Major Category"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("Observation: Average GPA varies across different major categories.")

        st.markdown("---")

        # ----------------------------------------------------------
        # Chart 4
        # ----------------------------------------------------------
        st.subheader("📊 Average Traditional Study Hours by Major Category")

        major_hours = filtered_df.groupby(
        "Major_Category",
        as_index=False
        )["Traditional_Study_Hours"].mean()

        fig = px.bar(
        major_hours,
        x="Major_Category",
        y="Traditional_Study_Hours",
        color="Major_Category",
        text_auto=".2f",
        title="Average Traditional Study Hours by Major Category",
        color_discrete_sequence=px.colors.qualitative.Dark24
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("Observation: Traditional study habits differ across major categories.")

        st.markdown("---")

        # ======================================================
        # Chart 5 : Average Weekly AI Usage by Major Category
        # ======================================================

        st.subheader("📊 Average Weekly AI Usage by Major Category")

        major = (
            filtered_df.groupby("Major_Category", as_index=False)["Weekly_GenAI_Hours"]
            .mean()
        )

        fig = px.bar(
            major,
            x="Major_Category",
            y="Weekly_GenAI_Hours",
            color="Major_Category",
            text_auto=".2f",
            title="Average Weekly AI Usage by Major Category",
            color_discrete_sequence=px.colors.qualitative.Plotly
        )
            
        

        fig.update_layout(
            xaxis_title="Major Category",
            yaxis_title="Average Weekly AI Hours",
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        Observation:

        • Average weekly AI usage differs across major categories.

        • Some disciplines rely more heavily on AI tools than others.

        • The variation suggests that AI adoption depends on academic requirements.

        • Students in AI-intensive majors tend to spend more hours using AI for learning.
        """)

        st.markdown("---")
        
        
    with tab3:
        # ==========================================
        # Chart 1 : Average GPA by Prompt Engineering Skill
        # ==========================================

        st.subheader("📊 Average Post Semester GPA by Prompt Engineering Skill")

        gpa_prompt = (
            filtered_df.groupby("Prompt_Engineering_Skill")["Post_Semester_GPA"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            gpa_prompt,
            x="Prompt_Engineering_Skill",
            y="Post_Semester_GPA",
            color="Prompt_Engineering_Skill",
            text_auto=".2f",
            title="Average Post Semester GPA by Prompt Engineering Skill"
        )

        fig.update_layout(
            xaxis_title="Prompt Engineering Skill",
            yaxis_title="Average Post Semester GPA"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        **Observation:**

        • Students with **Advanced** prompt engineering skills generally achieve a higher average Post Semester GPA.

        • Students with **Beginner** prompt engineering skills have comparatively lower academic performance.

        • This suggests that effective prompt engineering may help students use AI more efficiently for learning.
        """)

        st.markdown("---")
        
        # ==========================================
        # Chart 2 : Average GPA by Primary AI Use Case
        # ==========================================

        st.subheader("📊 Average Post Semester GPA by Primary AI Use Case")

        gpa_usecase = (
            filtered_df.groupby("Primary_Use_Case")["Post_Semester_GPA"]
            .mean()
            .reset_index()
        )

        gpa_usecase = gpa_usecase.sort_values(
            by="Post_Semester_GPA",
            ascending=False
        )

        fig = px.bar(
            gpa_usecase,
            x="Post_Semester_GPA",
            y="Primary_Use_Case",
            orientation="h",
            color="Post_Semester_GPA",
            text_auto=".2f",
            title="Average Post Semester GPA by Primary AI Use Case",
            color_continuous_scale="Viridis"
        )

        fig.update_layout(
            xaxis_title="Average Post Semester GPA",
            yaxis_title="Primary AI Use Case",
            coloraxis_colorbar_title="Average GPA"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        **Observation:**

        • Students use AI for different academic purposes such as coding, research, writing, brainstorming and learning.

        • Some AI use cases are associated with a higher average Post Semester GPA than others.

        • This indicates that the purpose for which AI is used may influence academic performance.

        • Productive academic use of AI appears to contribute more positively to GPA.
        """)

        st.markdown("---")
        
        
        # ==========================================
        # Chart 3 : Average GPA by Institutional Policy (Line Chart)
        # ==========================================

        st.subheader("📈 Average Post Semester GPA by Institutional Policy")

        gpa_policy = (
            filtered_df.groupby("Institutional_Policy", as_index=False)["Post_Semester_GPA"]
            .mean()
        )

        # Optional: define the correct order if these are your categories
        order = ["Restrictive", "Moderate", "Supportive"]

        if set(order).issubset(set(gpa_policy["Institutional_Policy"])):
            gpa_policy["Institutional_Policy"] = pd.Categorical(
                gpa_policy["Institutional_Policy"],
                categories=order,
                ordered=True
            )
            gpa_policy = gpa_policy.sort_values("Institutional_Policy")

        fig = px.line(
            gpa_policy,
            x="Institutional_Policy",
            y="Post_Semester_GPA",
            markers=True,
            title="Average Post Semester GPA by Institutional Policy"
        )

        fig.update_traces(line=dict(width=3), marker=dict(size=10))

        fig.update_layout(
            xaxis_title="Institutional Policy",
            yaxis_title="Average Post Semester GPA"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        **Observation:**

        • The average Post Semester GPA changes across different institutional AI policies.

        • More supportive AI policies are generally associated with better academic performance.

        • Proper institutional guidance helps students use AI responsibly for learning.
        """)

        st.markdown("---")
        
        # ==========================================
        # Chart 4 : Average Skill Retention Score by Tool Diversity
        # ==========================================

        st.subheader("📈 Average Skill Retention Score by Tool Diversity")

        tool = (
        filtered_df.groupby("Tool_Diversity", as_index=False)["Skill_Retention_Score"]
        .mean()
        )

        tool = tool.sort_values("Tool_Diversity")

        fig = px.line(
        tool,
        x="Tool_Diversity",
        y="Skill_Retention_Score",
        markers=True,
        title="Average Skill Retention Score by Tool Diversity"
        )

        fig.update_traces(
        line=dict(width=3),
        marker=dict(size=10)
        )

        fig.update_layout(
        xaxis_title="Tool Diversity",
        yaxis_title="Average Skill Retention Score"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        **Observation:**

        • Students using a wider variety of AI tools generally demonstrate better skill retention.

        • Moderate to high tool diversity is associated with improved learning outcomes.

        • Relying on multiple AI tools may help students explore concepts from different perspectives and strengthen understanding.
        """)
        st.markdown("---")
        # ==========================================
        # Chart 5 : Burnout Risk Level vs Post Semester GPA
        # ==========================================

        st.subheader("📦 Burnout Risk Level vs Post Semester GPA")

        fig = px.box(
        filtered_df,
        x="Burnout_Risk_Level",
        y="Post_Semester_GPA",
        color="Burnout_Risk_Level",
        points="outliers",
        title="Burnout Risk Level vs Post Semester GPA"
        )

        fig.update_layout(
        xaxis_title="Burnout Risk Level",
        yaxis_title="Post Semester GPA"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        Observation:

        • Students with different burnout risk levels show noticeable differences in Post Semester GPA.

        • Students with lower burnout risk generally maintain more consistent academic performance.

        • Higher burnout risk groups exhibit greater variation in GPA.

        • Managing stress and maintaining a balanced workload may contribute to better academic outcomes.
        """)

        st.markdown("---")

        st.success("""
        ### 🤖 AI Analysis Insights

        • Students with higher Prompt Engineering Skills generally achieve better academic performance, indicating that effective AI interaction can support learning.

        • The purpose of AI usage influences academic outcomes. Students using AI for productive academic tasks tend to perform better than those using it only for basic assistance.

        • Supportive Institutional AI Policies encourage responsible AI usage and are associated with improved Post Semester GPA.

        • Students who use a greater diversity of AI tools tend to demonstrate higher Skill Retention Scores, suggesting broader exposure to AI enhances learning.

        • Burnout Risk Level affects academic performance. Students with lower burnout risk generally maintain more stable GPAs, while higher burnout risk is associated with greater variation in academic results.

        • Overall, balanced AI usage combined with traditional study habits and effective prompt engineering contributes to better academic performance, improved skill retention, and healthier learning outcomes.
        """)
        
    with tab4:
        
        st.header("🔥 Correlation Analysis")

        st.subheader("📊 Correlation Heatmap")

        corr = filtered_df.select_dtypes(include="number").corr()

        fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto",
        title="Correlation Heatmap"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info("""
        Observation:

        • Positive correlations indicate variables that increase together.

        • Negative correlations indicate inverse relationships.

        • The heatmap helps identify the strongest relationships among academic and AI-related variables.
        """)

        st.markdown("---")
        
        st.success("""
        ### 📌 Statistical Insights

        🔹 The heatmap summarizes the relationships among all numerical variables.

        🔹 Positive values indicate variables moving in the same direction.

        🔹 Negative values indicate inverse relationships.

        🔹 Most variables show weak to moderate correlations.

        🔹 Student academic performance is influenced by multiple factors, including AI usage, traditional study hours, anxiety level, skill retention, and burnout risk.

        🔹 The heatmap helps identify important relationships for further analysis.
        """)