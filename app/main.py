
import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import datetime, timezone, timedelta

from database import (
    initialize_database,
    get_connection,
    get_vacancies,
    get_listings,
    add_vacancy,
    add_listing,
    update_vacancy_status,
    update_listing,
    add_review,
    get_reviews,
    get_status_history,
    get_audit_log,
)

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Vacancy Truth Layer",
    page_icon="V",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_database()

OFFICIAL_STATUSES = [
    "ACTIVE", "PAUSED", "FILLED", "CANCELLED", "UNKNOWN"
]

LISTING_STATUSES = [
    "ACTIVE", "EXPIRED", "REMOVED", "UNKNOWN"
]

FRESHNESS_DAYS = 7


# --------------------------------------------------
# DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080d18;
    --panel: #101827;
    --border: #243248;
    --blue: #3988ff;
    --text: #edf3ff;
    --muted: #8b9bb4;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'Manrope', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(8,13,24,0.9);
}

[data-testid="stSidebar"] {
    background: #0c1422;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #c4d0e3;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif;
    letter-spacing: -0.7px;
}

h1 {
    font-weight: 800;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #142139, #101827);
    border: 1px solid #263a57;
    border-radius: 14px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #98a9c2;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

[data-testid="stMetricValue"] {
    color: #f2f6ff;
    font-weight: 800;
}

.stButton > button,
.stDownloadButton > button {
    background: #246bdb;
    color: white;
    border: 1px solid #4388fa;
    border-radius: 9px;
    font-weight: 700;
    min-height: 42px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #347ff0;
    color: white;
    border-color: #69a4ff;
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #111d30;
    border-color: #2c405e;
    color: #edf3ff;
    border-radius: 8px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #243248;
    border-radius: 12px;
    overflow: hidden;
}

hr {
    border-color: #25344a;
}

.vt-eyebrow {
    color: #63a1ff;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
}

.vt-muted {
    color: #8b9bb4;
    font-size: 13px;
}

.vt-panel {
    background: #101827;
    border: 1px solid #26364d;
    border-radius: 14px;
    padding: 20px;
}

.vt-footer {
    color: #74859e;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
    padding-top: 20px;
}

[data-testid="stForm"] {
    background: #101827;
    border: 1px solid #26364d;
    padding: 22px;
    border-radius: 14px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# RECONCILIATION ENGINE
# --------------------------------------------------

def classify_listing(record):
    official = record["official_status"].upper()
    observed = record["listing_status"].upper()

    if official == "UNKNOWN" or observed == "UNKNOWN":
        return "UNVERIFIED"

    if (
        official in ["PAUSED", "FILLED", "CANCELLED"]
        and observed == "ACTIVE"
    ):
        return "MISMATCH"

    if official == "ACTIVE" and observed in ["EXPIRED", "REMOVED"]:
        return "REVIEW"

    try:
        checked = datetime.fromisoformat(record["last_checked"])

        if checked.tzinfo is None:
            checked = checked.replace(tzinfo=timezone.utc)

        age = datetime.now(timezone.utc) - checked.astimezone(timezone.utc)

        if age > timedelta(days=FRESHNESS_DAYS):
            return "STALE"

    except (ValueError, TypeError):
        return "UNVERIFIED"

    return "CONSISTENT"


def get_review_data():
    records = get_listings()

    for record in records:
        record["review_status"] = classify_listing(record)

    return records


def status_badge(status):
    colors = {
        "CONSISTENT": "#20b985",
        "MISMATCH": "#ff5964",
        "REVIEW": "#f0ad4e",
        "STALE": "#a78bfa",
        "UNVERIFIED": "#8b9bb4",
    }

    color = colors.get(status, "#8b9bb4")

    return (
        f'<span style="background:{color}20;'
        f'color:{color};padding:5px 10px;'
        f'border-radius:20px;font-size:11px;'
        f'font-weight:700;">{status}</span>'
    )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.markdown(
        '<div class="vt-eyebrow">INTELLIGENCE PLATFORM</div>',
        unsafe_allow_html=True,
    )

    st.markdown("## VTL / 001")
    st.caption("VACANCY TRUTH LAYER")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Command Center",
            "Vacancy Registry",
            "Public Listings",
            "Investigation Center",
            "Add Vacancy",
            "Add Listing",
            "Status Management",
            "Evidence & History",
            "Audit Log",
        ],
        label_visibility="visible",
    )

    st.divider()

    st.markdown("**SYSTEM STATUS**")
    st.markdown(
        '<span style="color:#20b985;">●</span> '
        "Local database connected",
        unsafe_allow_html=True,
    )

    st.caption("VERSION 2.0 / RESEARCH MVP")
    st.caption("DEMONSTRATION ENVIRONMENT")


# --------------------------------------------------
# DATA
# --------------------------------------------------

vacancies = get_vacancies()
records = get_review_data()
reviews = get_reviews()

total_vacancies = len(vacancies)
total_listings = len(records)

counts = {
    name: sum(r["review_status"] == name for r in records)
    for name in [
        "CONSISTENT",
        "MISMATCH",
        "REVIEW",
        "STALE",
        "UNVERIFIED",
    ]
}


# --------------------------------------------------
# COMMAND CENTER
# --------------------------------------------------

if page == "Command Center":

    st.markdown(
        '<div class="vt-eyebrow">OVERVIEW / MONITORING SYSTEM</div>',
        unsafe_allow_html=True,
    )

    st.title("Command Center")
    st.markdown(
        '<div class="vt-muted">Monitor vacancy records, '
        'public listing observations and potential status drift.</div>',
        unsafe_allow_html=True,
    )

    st.write("")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Official Vacancies", total_vacancies)
    c2.metric("Public Listings", total_listings)
    c3.metric("Potential Mismatches", counts["MISMATCH"])
    c4.metric("Requires Attention", counts["REVIEW"] + counts["STALE"])

    st.write("")
    st.divider()

    left, right = st.columns([1.65, 1])

    with left:
        st.subheader("Investigation Queue")
        st.caption("Latest recorded public listing observations")

        if records:
            df = pd.DataFrame(records)

            columns = [
                "vacancy_code",
                "job_title",
                "company",
                "platform",
                "official_status",
                "listing_status",
                "review_status",
            ]

            st.dataframe(
                df[columns],
                width="stretch",
                hide_index=True,
            )
        else:
            st.info("No listing observations registered.")

    with right:
        st.subheader("Status Distribution")
        st.caption("Classification of recorded observations")

        chart_df = pd.DataFrame({
            "Classification": list(counts.keys()),
            "Records": list(counts.values()),
        })

        if total_listings:
            fig = px.pie(
                chart_df,
                names="Classification",
                values="Records",
                hole=0.68,
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#dce7f8",
                showlegend=True,
                legend=dict(
                    orientation="h",
                    y=-0.15,
                ),
                margin=dict(t=10, b=10, l=10, r=10),
            )

            st.plotly_chart(fig, width="stretch")
        else:
            st.info("No data available for chart.")

    st.divider()

    st.subheader("Classification Summary")

    summary_columns = st.columns(5)

    for column, (name, value) in zip(summary_columns, counts.items()):
        with column:
            st.markdown(status_badge(name), unsafe_allow_html=True)
            st.markdown(f"### {value}")

    st.info(
        "A mismatch indicates inconsistent recorded statuses. "
        "It does not establish employer intent or prove a fake job."
    )


# --------------------------------------------------
# VACANCY REGISTRY
# --------------------------------------------------

elif page == "Vacancy Registry":

    st.markdown('<div class="vt-eyebrow">DATA / OFFICIAL RECORDS</div>',
                unsafe_allow_html=True)

    st.title("Vacancy Registry")
    st.caption("Employer-authorized vacancy records.")

    search = st.text_input(
        "Search vacancies",
        placeholder="Search reference, title or company...",
    )

    filtered = vacancies

    if search:
        filtered = [
            v for v in vacancies
            if search.lower() in (
                v["vacancy_code"] + " " +
                v["job_title"] + " " +
                v["company"]
            ).lower()
        ]

    if filtered:
        df = pd.DataFrame(filtered)

        st.dataframe(
            df[
                [
                    "vacancy_code",
                    "job_title",
                    "company",
                    "official_status",
                    "source_name",
                    "updated_at",
                ]
            ],
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("No matching vacancy records found.")

    st.write("")
    st.caption(f"{len(filtered)} matching records")


# --------------------------------------------------
# PUBLIC LISTINGS
# --------------------------------------------------

elif page == "Public Listings":

    st.markdown('<div class="vt-eyebrow">DATA / EXTERNAL OBSERVATIONS</div>',
                unsafe_allow_html=True)

    st.title("Public Listings")
    st.caption("Recorded observations from recruitment channels.")

    if records:
        df = pd.DataFrame(records)

        search = st.text_input(
            "Filter listings",
            placeholder="Search company, job or platform...",
        )

        if search:
            df = df[
                df.astype(str).apply(
                    lambda col: col.str.contains(
                        search, case=False, na=False
                    )
                ).any(axis=1)
            ]

        st.dataframe(
            df[
                [
                    "vacancy_code",
                    "job_title",
                    "company",
                    "platform",
                    "listing_status",
                    "last_checked",
                    "review_status",
                ]
            ],
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("No public listing observations available.")


# --------------------------------------------------
# INVESTIGATION CENTER
# --------------------------------------------------

elif page == "Investigation Center":

    st.markdown('<div class="vt-eyebrow">OPERATIONS / REVIEW WORKFLOW</div>',
                unsafe_allow_html=True)

    st.title("Investigation Center")
    st.caption("Review potential inconsistencies using recorded evidence.")

    flagged = [
        r for r in records
        if r["review_status"] in [
            "MISMATCH", "REVIEW", "STALE", "UNVERIFIED"
        ]
    ]

    st.metric("Records requiring review", len(flagged))

    if flagged:
        for record in flagged:

            with st.expander(
                f'{record["vacancy_code"]} | '
                f'{record["job_title"]} | '
                f'{record["platform"]} | '
                f'{record["review_status"]}'
            ):
                st.write(f'**Company:** {record["company"]}')
                st.write(f'**Official status:** {record["official_status"]}')
                st.write(f'**Observed status:** {record["listing_status"]}')
                st.write(f'**Last checked:** {record["last_checked"]}')
                st.write(f'**Evidence notes:** {record["notes"] or "None"}')

                if record["listing_url"]:
                    st.write(f'**Listing URL:** {record["listing_url"]}')

                st.divider()

                with st.form(f'review_{record["id"]}'):
                    reviewer = st.text_input(
                        "Reviewer",
                        value="Local reviewer",
                        key=f"reviewer_{record['id']}",
                    )

                    decision = st.selectbox(
                        "Investigation decision",
                        [
                            "CONFIRMED_MISMATCH",
                            "NO_MISMATCH_FOUND",
                            "NEEDS_MORE_EVIDENCE",
                            "ESCALATED",
                        ],
                        key=f"decision_{record['id']}",
                    )

                    notes = st.text_area(
                        "Review notes",
                        key=f"notes_{record['id']}",
                    )

                    submitted = st.form_submit_button("Save Review")

                    if submitted:
                        add_review(
                            record["id"],
                            decision,
                            reviewer,
                            notes,
                        )
                        st.success("Review saved.")
                        st.rerun()

    else:
        st.success("No records currently require review.")

    st.divider()
    st.subheader("Previous Review Decisions")

    if reviews:
        st.dataframe(
            pd.DataFrame(reviews),
            width="stretch",
            hide_index=True,
        )
    else:
        st.caption("No investigation decisions recorded yet.")


# --------------------------------------------------
# ADD VACANCY
# --------------------------------------------------

elif page == "Add Vacancy":

    st.markdown('<div class="vt-eyebrow">DATA ENTRY / OFFICIAL SOURCE</div>',
                unsafe_allow_html=True)

    st.title("Register Vacancy")
    st.caption("Add a vacancy from an employer-authorized source.")

    with st.form("add_vacancy_form"):

        code = st.text_input("Vacancy reference", placeholder="VT-004")
        title = st.text_input("Job title", placeholder="Data Analyst")
        company = st.text_input("Company name")

        status = st.selectbox(
            "Official status",
            OFFICIAL_STATUSES,
        )

        source = st.text_input(
            "Source name",
            value="Employer-authorized record",
        )

        submitted = st.form_submit_button(
            "Register Vacancy",
            width="stretch",
        )

        if submitted:
            if not all([
                code.strip(),
                title.strip(),
                company.strip(),
                source.strip(),
            ]):
                st.error("Complete all required fields.")
            else:
                try:
                    add_vacancy(
                        code,
                        title,
                        company,
                        status,
                        source,
                    )
                    st.success("Vacancy registered.")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Registration failed: {exc}")


# --------------------------------------------------
# ADD LISTING
# --------------------------------------------------

elif page == "Add Listing":

    st.markdown('<div class="vt-eyebrow">DATA ENTRY / PUBLIC SOURCE</div>',
                unsafe_allow_html=True)

    st.title("Register Public Listing")

    if not vacancies:
        st.warning("Register a vacancy before adding public listings.")

    else:
        options = {
            f'{v["vacancy_code"]} | {v["job_title"]} | {v["company"]}': v["id"]
            for v in vacancies
        }

        with st.form("add_listing_form"):

            selected = st.selectbox(
                "Associated official vacancy",
                list(options.keys()),
            )

            platform = st.text_input(
                "Platform",
                placeholder="Company Careers Page",
            )

            url = st.text_input(
                "Listing URL",
                placeholder="https://example.com/jobs/123",
            )

            status = st.selectbox(
                "Observed listing status",
                LISTING_STATUSES,
            )

            notes = st.text_area(
                "Evidence notes",
                placeholder="Describe what was observed...",
            )

            submitted = st.form_submit_button(
                "Save Listing Observation",
                width="stretch",
            )

            if submitted:
                if not platform.strip():
                    st.error("Platform name is required.")
                else:
                    add_listing(
                        options[selected],
                        platform,
                        url,
                        status,
                        notes,
                    )
                    st.success("Listing observation saved.")
                    st.rerun()


# --------------------------------------------------
# STATUS MANAGEMENT
# --------------------------------------------------

elif page == "Status Management":

    st.markdown('<div class="vt-eyebrow">OPERATIONS / RECORD UPDATES</div>',
                unsafe_allow_html=True)

    st.title("Status Management")

    tab1, tab2 = st.tabs([
        "Official Vacancy Status",
        "Public Listing Observation",
    ])

    with tab1:
        if vacancies:
            options = {
                f'{v["vacancy_code"]} | {v["job_title"]} | {v["official_status"]}': v["id"]
                for v in vacancies
            }

            selected = st.selectbox(
                "Select vacancy",
                list(options.keys()),
                key="official_select",
            )

            new_status = st.selectbox(
                "New official status",
                OFFICIAL_STATUSES,
                key="official_status",
            )

            if st.button("Update Official Status"):
                try:
                    update_vacancy_status(
                        options[selected],
                        new_status,
                    )
                    st.success("Official status updated and history recorded.")
                    st.rerun()
                except Exception as exc:
                    st.error(str(exc))
        else:
            st.info("No vacancies available.")

    with tab2:
        if records:
            listing_options = {
                f'{r["vacancy_code"]} | {r["platform"]} | Listing #{r["id"]}': r
                for r in records
            }

            selected_listing = st.selectbox(
                "Select public listing",
                list(listing_options.keys()),
                key="listing_select",
            )

            record = listing_options[selected_listing]

            new_listing_status = st.selectbox(
                "New observed status",
                LISTING_STATUSES,
                index=LISTING_STATUSES.index(record["listing_status"]),
            )

            observation_notes = st.text_area(
                "Updated observation notes",
                value=record["notes"] or "",
            )

            if st.button("Save New Observation"):
                try:
                    update_listing(
                        record["id"],
                        new_listing_status,
                        observation_notes,
                    )
                    st.success("Listing observation updated.")
                    st.rerun()
                except Exception as exc:
                    st.error(str(exc))
        else:
            st.info("No listings available.")


# --------------------------------------------------
# EVIDENCE AND HISTORY
# --------------------------------------------------

elif page == "Evidence & History":

    st.markdown('<div class="vt-eyebrow">TRACEABILITY / EVIDENCE RECORDS</div>',
                unsafe_allow_html=True)

    st.title("Evidence & History")

    tab1, tab2 = st.tabs([
        "Official Status History",
        "Recorded Observations",
    ])

    with tab1:
        history = get_status_history()

        if history:
            st.dataframe(
                pd.DataFrame(history),
                width="stretch",
                hide_index=True,
            )
        else:
            st.info("No status changes recorded.")

    with tab2:
        if records:
            evidence_df = pd.DataFrame(records)

            st.dataframe(
                evidence_df[
                    [
                        "vacancy_code",
                        "job_title",
                        "company",
                        "platform",
                        "listing_url",
                        "listing_status",
                        "last_checked",
                        "notes",
                    ]
                ],
                width="stretch",
                hide_index=True,
            )
        else:
            st.info("No evidence observations available.")


# --------------------------------------------------
# AUDIT LOG
# --------------------------------------------------

elif page == "Audit Log":

    st.markdown('<div class="vt-eyebrow">SYSTEM / AUDIT TRAIL</div>',
                unsafe_allow_html=True)

    st.title("Audit Log")
    st.caption("Chronological record of application activities.")

    audit = get_audit_log()

    if audit:
        st.dataframe(
            pd.DataFrame(audit),
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("No audit events available.")


# --------------------------------------------------
# EXPORT
# --------------------------------------------------

st.divider()

st.subheader("Export Center")

if records:
    export_df = pd.DataFrame(records)

    csv_data = export_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Investigation Report CSV",
        data=csv_data,
        file_name="vacancy_truth_layer_report.csv",
        mime="text/csv",
    )

else:
    st.caption("Register listing observations to enable exports.")


st.markdown("""
<div class="vt-footer">
VACANCY TRUTH LAYER // OPEN-SOURCE RESEARCH MVP
<br>
STATUS EVIDENCE · TRACEABILITY · TRANSPARENT REVIEW
<br>
DEMONSTRATION DATA ONLY · NO LIVE JOB BOARD INTEGRATIONS
</div>
""", unsafe_allow_html=True)

