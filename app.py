import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.parser import extract_text_from_docx

from utils.skill_extractor import extract_skills

from utils.semantic_matcher import calculate_similarity

from utils.ats_calculator import missing_skills

from utils.chart_generator import pie_chart

from utils.suggestion_engine import generate_resume_suggestions

from utils.chatbot import ask_career_question

from utils.role_skills import get_role_skills

from utils.recommend_roles import recommend_roles

from utils.keyword_intelligence import analyze_job_market

from utils.live_jobs import fetch_live_jobs

# from utils.applybot_utils import generate_hr_email

from utils.applybot_engine import fetch_and_rank_jobs


# ===================================================== #
# PAGE CONFIG
# ===================================================== #

st.set_page_config(
    page_title="AI Resume Optimizer",
    page_icon="📄",
    layout="wide"
)


# ===================================================== #
# CUSTOM CSS
# ===================================================== #

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stMetric {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #00FFD1 !important;
    font-size: 32px !important;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: white !important;
    font-size: 18px !important;
}

div[data-testid="stSidebar"] {
    background-color: #111827;
}

h1, h2, h3 {
    color: #00ADB5;
}

</style>
""", unsafe_allow_html=True)


# ===================================================== #
# SIDEBAR
# ===================================================== #

st.sidebar.title("🚀 CareerCopilot AI")

st.sidebar.markdown("""
### Intelligent Career Automation Platform

#### Core Features
✅ Resume Parsing & Analysis  
✅ ATS Match Scoring  
✅ Skill Gap Detection  
✅ Industry Skill Intelligence  
✅ AI Resume Optimization  
✅ AI Career Chatbot  
✅ Semantic Role Detection  
✅ Live Job Recommendation  
✅ AI Apply Bot Automation  
✅ Geolocation-Based Company Finder  
✅ Keyword Market Analysis  
✅ Resume-to-Job Semantic Matching  

---

### Project Workflow

📄 Upload Resume  
    
🧠 Extract Resume Content  

🔍 Detect Skills & Roles using NLP  
      
📊 Perform ATS & Skill Analysis  
      
🧩 Detect Missing Industry Skills  
     
🤖 Generate AI Resume Suggestions  
      
🌐 Fetch Live Jobs from APIs  
         
🎯 Match Resume with Best Jobs  
      
📨 Generate HR Application Emails  
      
🚀 Apply Through AI Apply Bot
""")


# ===================================================== #
# MAIN TITLE
# ===================================================== #

st.title("AI Resume Optimizer & ATS Analyzer")

st.markdown("""
### AI-Powered Resume Intelligence Platform

Analyze resumes, calculate ATS score,
detect missing skills, and optimize resumes
using AI & NLP.
""")


# ===================================================== #
# FILE UPLOAD
# ===================================================== #

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)


# ===================================================== #
# MAIN APP
# ===================================================== #

if uploaded_file:

    # ================================================= #
    # RESUME EXTRACTION
    # ================================================= #

    if uploaded_file.name.endswith(".pdf"):

        resume_text = extract_text_from_pdf(
            uploaded_file
        )

    else:

        resume_text = extract_text_from_docx(
            uploaded_file
        )

    # ================================================= #
    # SKILL EXTRACTION
    # ================================================= #

    skills = extract_skills(resume_text)

    resume_skill_set = set(
        [skill.lower() for skill in skills]
    )

    similarity_score = 0
    missing = []
    matched_skills = []
    suggestions = ""

    # ================================================= #
    # TABS
    # ================================================= #

    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "Resume Overview",
        "ATS Analyzer",
        "Target Role Analyzer",
        "AI Suggestions",
        "Career Chatbot",
        "Keyword Intelligence",
        "Apply Bot",
        "Company Finder"
    ])

    # ================================================= #
    # TAB 1 → RESUME OVERVIEW
    # ================================================= #

    with tab1:

        st.header("📄 Resume Overview")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Skills Found",
                len(skills)
            )

        with col2:

            st.metric(
                "Resume Length",
                len(resume_text.split())
            )

        with st.expander(
            "View Extracted Resume"
        ):

            st.write(resume_text[:4000])

        st.subheader("Detected Skills")

        cols = st.columns(3)

        for index, skill in enumerate(skills):

            cols[index % 3].success(
                f"✅ {skill}"
            )

        st.subheader("Uploaded File Details")

        st.info(
            f"📄 File Name: {uploaded_file.name}"
        )

        st.info(
            f"📦 File Size: {round(uploaded_file.size/1024,2)} KB"
        )

        recommended_roles = recommend_roles(
            resume_text
        )

        st.subheader("Top Recommended Roles")

        for role, score in recommended_roles:

            st.success(
                f"{role} → {round(score*100,2)}% Match"
            )

    # ================================================= #
    # TAB 2 → ATS ANALYZER
    # ================================================= #

    with tab2:

        st.header("🎯 ATS Analyzer")

        jd = st.text_area(
            "Paste Job Description"
        )

        if jd:

            with st.spinner(
                "Calculating ATS Score..."
            ):

                similarity_score = calculate_similarity(
                    resume_text,
                    jd
                )

            missing = missing_skills(
                resume_text,
                jd
            )

            matched_skills = list(
                resume_skill_set - set(missing)
            )

            matched_count = len(
                matched_skills
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "ATS Score",
                    f"{similarity_score:.2f}%"
                )

            with col2:

                st.metric(
                    "Matched Skills",
                    matched_count
                )

            with col3:

                st.metric(
                    "Missing Skills",
                    len(missing)
                )

            st.subheader(
                "ATS Compatibility"
            )

            st.progress(
                int(similarity_score)
            )

            ats_chart = pie_chart(
                matched_count,
                len(missing),
                "ATS Skill Match Analysis"
            )

            st.plotly_chart(
                ats_chart,
                use_container_width=True
            )

            st.subheader(
                "Matched Skills From JD"
            )

            cols = st.columns(3)

            for index, skill in enumerate(
                matched_skills
            ):

                cols[index % 3].success(
                    f"✅ {skill}"
                )

            st.subheader(
                "Missing Skills From JD"
            )

            cols = st.columns(3)

            for index, skill in enumerate(
                missing
            ):

                cols[index % 3].warning(
                    f"❌ {skill}"
                )

            semantic_component = (
                similarity_score * 0.7
            )

            total_skills = (
                matched_count +
                len(missing)
            )

            if total_skills > 0:

                skill_component = (
                    (
                        matched_count /
                        total_skills
                    ) * 100 * 0.3
                )

            else:

                skill_component = 0

            st.subheader(
                "ATS Score Breakdown"
            )

            st.write(
                f"Semantic Match Contribution: {semantic_component:.2f}"
            )

            st.write(
                f"Skill Match Contribution: {skill_component:.2f}"
            )

            resume_quality = (
                len(skills) * 5
            ) + (
                similarity_score * 0.5
            )

            resume_quality = min(
                resume_quality,
                100
            )

            st.metric(
                "Resume Quality Score",
                f"{resume_quality:.2f}%"
            )

        else:

            st.info(
                "Please paste Job Description."
            )

    # ================================================= #
    # TAB 3 → TARGET ROLE ANALYZER
    # ================================================= #

    with tab3:

        st.header(
            "📌 Target Role Skill Analysis"
        )

        job_role = st.text_input(
            "Enter Target Job Role",
            placeholder="Example: Data Engineer"
        )

        if job_role:

            role_skills = get_role_skills(
                job_role
            )

            # ---------- Unknown Role ---------- #

            if len(role_skills) == 0:

                st.warning(
                    "Role not available in skill database yet."
                )

            else:

                role_skill_set = set(
                    [
                        skill.lower()
                        for skill in role_skills
                    ]
                )

                matched = list(
                    resume_skill_set.intersection(
                        role_skill_set
                    )
                )

                role_missing = list(
                    role_skill_set -
                    resume_skill_set
                )

                role_score = (
                    len(matched)
                    /
                    len(role_skills)
                ) * 100

                # ---------- Metrics ---------- #

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Role Readiness",
                        f"{role_score:.2f}%"
                    )

                with col2:

                    st.metric(
                        "Matched Skills",
                        len(matched)
                    )

                with col3:

                    st.metric(
                        "Missing Skills",
                        len(role_missing)
                    )

                # ---------- Pie Chart ---------- #

                role_chart = pie_chart(
                    len(matched),
                    len(role_missing),
                    "Role Skill Match Analysis"
                )

                st.plotly_chart(
                    role_chart,
                    use_container_width=True
                )

                # ---------- Matched Skills ---------- #

                st.subheader(
                    "Matched Role Skills"
                )

                cols = st.columns(3)

                for index, skill in enumerate(
                    matched
                ):

                    cols[index % 3].success(
                        f"✅ {skill}"
                    )

                # ---------- Missing Skills ---------- #

                st.subheader(
                    "Missing Role Skills"
                )

                cols = st.columns(3)

                for index, skill in enumerate(
                    role_missing
                ):

                    cols[index % 3].warning(
                        f"❌ {skill}"
                    )

    # ================================================= #
    # TAB 4 → AI SUGGESTIONS
    # ================================================= #

    with tab4:

        st.header(
            "🚀 AI Resume Suggestions"
        )

        jd_for_ai = st.text_area(
            "Paste JD For AI Suggestions"
        )

        if jd_for_ai:

            if st.button(
                "Generate AI Suggestions"
            ):

                with st.spinner(
                    "Generating AI Suggestions..."
                ):

                    suggestions = (
                        generate_resume_suggestions(
                            resume_text,
                            jd_for_ai
                        )
                    )

                st.write(suggestions)

                st.download_button(
                    label="Download Suggestions",
                    data=suggestions,
                    file_name="resume_suggestions.txt",
                    mime="text/plain"
                )

    # ================================================= #
    # TAB 5 → CHATBOT
    # ================================================= #

    with tab5:

        st.header(
            "🤖 AI Career Chatbot"
        )

        question = st.text_input(
            "Ask Career Question"
        )

        if st.button("Ask AI"):

            with st.spinner(
                "AI is Thinking..."
            ):

                answer = ask_career_question(
                    question
                )

            st.write(answer)
    

    with tab6:

        st.header("Keyword Intelligence")

        job_role = st.text_input(
        "Enter Job Role",
        key="keyword_role"
        )

        if st.button(
        "Analyze Market Skills"
        ):

            with st.spinner(
            "Fetching Jobs..."
            ):

                df, total_jobs = (
                    analyze_job_market(
                        job_role
                    )
                )

            if df is not None:

                st.success(
                f"Total Jobs Found: {total_jobs}"
                )

                st.subheader(
                "Most Demanded Skills"
                )

                st.dataframe(
                df,
                use_container_width=True
                )

            else:

                st.error(
                "No matching jobs found."
                )


    with tab7:

        st.header("AI Apply Bot")

        st.markdown("""
Automatically matches your resume
with live jobs using AI embeddings.
""")

        if st.button("Find & Apply Jobs"):

            with st.spinner(
            "Finding best jobs..."
        ):

                jobs_df = fetch_and_rank_jobs(
                resume_text,
                skills
                )

            st.success(
                f"{len(jobs_df)} jobs matched!"
            )

            st.dataframe(
                jobs_df[
                    [
                    "Company",
                    "Role",
                    "Location",
                    "Match Score"
                    ]
                ],
                use_container_width=True
            )

            st.subheader(
            "Generated HR Emails"
            )

            for index, row in jobs_df.iterrows():

                st.markdown(
                    f"### {row['Company']} - {row['Role']}"
                )

                st.link_button(
                    "Open Apply Link",
                    row["Apply Link"]
                )

                st.text_area(
                f"HR Email for {row['Company']}",
                row["HR Email"],
                height=220
                )

    with tab8:

        st.header(
        "Geolocation Company Finder"
    )

        if st.button("Find Live Jobs"):

            jobs = fetch_live_jobs()

            matched_jobs = []

            for job in jobs:

                title = str(
                    job.get(
                    "position",
                    ""
                    )
                ).lower()

                tags = " ".join(
                    job.get(
                    "tags",
                    []
                    )
                ).lower()

                combined = title + " " + tags

                for skill in skills:

                    if skill.lower() in combined:

                        matched_jobs.append({

                        "Company":
                        job.get(
                            "company",
                            ""
                        ),

                        "Role":
                        job.get(
                            "position",
                            ""
                        ),

                        "Location":
                        job.get(
                            "location",
                            "Remote"
                        ),

                        "Apply Link":
                        job.get(
                            "url",
                            ""
                        )
                        })

                        break

            import pandas as pd

            df = pd.DataFrame(
            matched_jobs
            )

            st.dataframe(
            df.head(20),
            use_container_width=True
            )


    # ================================================= #
    # FOOTER
    # ================================================= #

    st.markdown("---")

    st.caption(
        "AI Resume Optimizer & ATS Analyzer | Built using NLP + GenAI"
    )

# ===================================================== #
# NO FILE
# ===================================================== #

else:

    st.info(
        "Please upload a resume to begin analysis."
    )