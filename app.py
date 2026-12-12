
import streamlit as st
import pandas as pd

from main import run_market_scout, resume_market_scout


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Talent Market Scout AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>
    .main-title {
        font-size: 36px;
        font-weight: 750;
        color: #1F3A5F;
    }

    .subtitle {
        font-size: 16px;
        color: #64748b;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 650;
        color: #1F3A5F;
    }

    div[data-testid="stMetric"] {
        background-color: #F4F7FB;
        border: 1px solid #E2E8F0;
        padding: 15px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "workflow_result" not in st.session_state:
    st.session_state.workflow_result = None

if "thread_id" not in st.session_state:
    st.session_state.thread_id = None

if "clarification_required" not in st.session_state:
    st.session_state.clarification_required = False


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("📊 Talent Market Scout")

    st.caption("AI-powered talent market intelligence")

    st.divider()

    st.subheader("About the Project")

    st.write(
        """
        Talent Market Scout AI analyzes real job listings
        to identify market demand, salary patterns,
        required skills, and hiring trends.
        """
    )

    st.divider()

    st.subheader("Technology Stack")

    st.write(
        """
        - Python
        - LangGraph
        - Gemini AI
        - Adzuna Jobs API
        - Streamlit
        - Pydantic
        """
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">Talent Market Scout AI</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    'Explore job-market demand, compensation trends, '
    'and in-demand skills using AI.'
    '</div>',
    unsafe_allow_html=True,
)

st.divider()


# --------------------------------------------------
# JOB SEARCH FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Job Market Analysis</div>',
    unsafe_allow_html=True,
)

with st.form("job_search_form"):

    col1, col2 = st.columns(2)

    with col1:
        job_title = st.text_input(
            "Job Title",
            placeholder="Example: Data Scientist",
        )

    with col2:
        location = st.text_input(
            "Location",
            placeholder="Example: Delhi, India",
        )

    experience_level = st.selectbox(
        "Experience Level",
        [
            "Not specified",
            "Entry Level",
            "Fresher",
            "Internship",
            "Mid Level",
            "Senior Level",
        ],
    )

    submitted = st.form_submit_button(
        "Analyze Job Market",
        type="primary",
        use_container_width=True,
    )


# --------------------------------------------------
# START WORKFLOW
# --------------------------------------------------

if submitted:

    st.session_state.workflow_result = None
    st.session_state.thread_id = None
    st.session_state.clarification_required = False

    if not job_title.strip() or not location.strip():

        st.warning(
            "Please enter both a job title and location."
        )

    else:

        with st.spinner(
            "Searching job listings and analyzing the market..."
        ):

            try:
                response = run_market_scout(
                    job_title=job_title.strip(),
                    location=location.strip(),
                    experience_level=experience_level,
                )

                st.session_state.thread_id = response["thread_id"]

                st.session_state.workflow_result = response["result"]

                st.session_state.clarification_required = bool(
                    response["result"].get("__interrupt__")
                )

            except Exception as exc:

                st.error(f"Application error: {exc}")


# --------------------------------------------------
# HUMAN-IN-THE-LOOP CLARIFICATION
# --------------------------------------------------

if st.session_state.clarification_required:

    result = st.session_state.workflow_result

    interruption = result["__interrupt__"][0]

    st.warning("Additional information required")

    st.write(
        interruption.value.get(
            "message",
            "Please provide the missing job details.",
        )
    )

    with st.form("clarification_form"):

        updated_title = st.text_input("Job Title")

        updated_location = st.text_input("Location")

        updated_experience = st.text_input(
            "Experience Level (optional)"
        )

        clarification_submitted = st.form_submit_button(
            "Submit Details",
            type="primary",
        )

    if clarification_submitted:

        if not updated_title.strip() or not updated_location.strip():

            st.warning(
                "Job title and location are required."
            )

        else:

            clarification = {
                "job_title": updated_title.strip(),
                "location": updated_location.strip(),
                "experience_level": (
                    updated_experience.strip()
                    or experience_level
                ),
            }

            with st.spinner("Resuming market analysis..."):

                try:
                    response = resume_market_scout(
                        thread_id=st.session_state.thread_id,
                        clarification=clarification,
                    )

                    st.session_state.workflow_result = response["result"]

                    st.session_state.clarification_required = bool(
                        response["result"].get("__interrupt__")
                    )

                    st.rerun()

                except Exception as exc:

                    st.error(f"Unable to resume workflow: {exc}")


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if (
    st.session_state.workflow_result
    and not st.session_state.clarification_required
):

    result = st.session_state.workflow_result

    st.divider()

    st.markdown(
        '<div class="section-title">Market Analysis Results</div>',
        unsafe_allow_html=True,
    )

    # Workflow status
    st.caption(
        f"Workflow status: {result.get('status', 'Unknown')}"
    )

    if result.get("errors"):

        for error in result["errors"]:
            st.error(error)

    # Job listing metrics
    total_jobs = result.get("total_jobs_found", 0)

    demand = result.get("demand_analysis", {})

    salary = result.get("salary_analysis", {})

    skills = result.get("skills_analysis", {})

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Jobs Retrieved",
            total_jobs,
        )

    with col2:
        st.metric(
            "Observed Listing Level",
            demand.get("demand_level", "Unknown"),
        )

    with col3:
        st.metric(
            "Jobs With Salary Data",
            salary.get("jobs_with_salary", 0),
        )

    # Demand analysis
    st.divider()

    st.subheader("📈 Job Demand Analysis")

    st.write(
        demand.get(
            "demand_insight",
            "No demand analysis available.",
        )
    )

    st.caption(
        "Listing volume reflects the retrieved sample, "
        "not the total number of vacancies in the market."
    )

    # Salary analysis
    st.divider()

    st.subheader("💰 Salary Analysis")

    salary_col1, salary_col2, salary_col3 = st.columns(3)

    with salary_col1:
        st.metric(
            "Average Salary",
            salary.get("average_salary") or "Not available",
        )

    with salary_col2:
        st.metric(
            "Median Salary",
            salary.get("median_salary") or "Not available",
        )

    with salary_col3:
        st.metric(
            "Salary Records",
            salary.get("jobs_with_salary", 0),
        )

    st.write(
        salary.get(
            "salary_insight",
            "No salary information available.",
        )
    )

    # Skills analysis
    st.divider()

    st.subheader("🧠 In-Demand Skills")

    technical_skills = skills.get("technical_skills", [])

    soft_skills = skills.get("soft_skills", [])

    skill_col1, skill_col2 = st.columns(2)

    with skill_col1:

        st.markdown("**Technical Skills**")

        if technical_skills:
            for skill in technical_skills:
                st.markdown(f"- {skill}")
        else:
            st.info("No technical skills identified.")

    with skill_col2:

        st.markdown("**Soft Skills**")

        if soft_skills:
            for skill in soft_skills:
                st.markdown(f"- {skill}")
        else:
            st.info("No soft skills identified.")

    # Job listing table
    st.divider()

    st.subheader("💼 Retrieved Job Listings")

    job_results = result.get("job_results", [])

    if job_results:

        jobs_df = pd.DataFrame(job_results)

        display_columns = [
            column
            for column in [
                "job_title",
                "company",
                "location",
                "salary_min",
                "salary_max",
                "redirect_url",
            ]
            if column in jobs_df.columns
        ]

        st.dataframe(
            jobs_df[display_columns],
            use_container_width=True,
            hide_index=True,
        )

    else:

        st.info("No job listings were retrieved.")

    # AI-generated report
    st.divider()

    st.subheader("🤖 AI-Generated Talent Market Report")

    final_report = result.get("final_report")

    if final_report:

        with st.expander(
            "View Complete AI Market Report",
            expanded=True,
        ):

            st.json(final_report)

        report_json = pd.Series(final_report).to_json(
            indent=2,
            force_ascii=False,
        )

        st.download_button(
            "Download Report (JSON)",
            data=report_json,
            file_name="talent_market_report.json",
            mime="application/json",
        )

    else:

        st.warning(
            "The AI report was not generated. "
            "Check the error messages above."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Talent Market Scout AI | AI-powered talent market intelligence"
)
