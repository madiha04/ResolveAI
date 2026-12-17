import html

import pandas as pd
import streamlit as st

from styles import apply_styles
from troubleshooter import troubleshoot
from ai_agent import ask_ai
from ticket_agent import generate_ticket
from database import (
    create_database,
    create_ticket,
    get_tickets,
    update_ticket_status,
    get_ticket_stats
)
# =====================================
# CONFIGURATION
# =====================================

st.set_page_config(
    page_title="ResolveAI | Midnight Pro",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_styles()
create_database()

if "messages" not in st.session_state:
    st.session_state.messages = []

# AI-generated ticket draft
if "ticket_draft" not in st.session_state:
    st.session_state.ticket_draft = None

# Track which conversation the draft belongs to
if "ticket_draft_source" not in st.session_state:
    st.session_state.ticket_draft_source = None

if "flash_message" not in st.session_state:
    st.session_state.flash_message = None


# =====================================
# HELPER FUNCTIONS
# =====================================

def page_header(label, title, description):
    st.markdown(
        f"""
        <div class="eyebrow">{html.escape(label)}</div>
        <div class="page-title">{html.escape(title)}</div>
        <div class="page-description">
            {html.escape(description)}
        </div>
        """,
        unsafe_allow_html=True
    )


def section_heading(title):
    st.markdown(
        f'<div class="section-label">{html.escape(title)}</div>',
        unsafe_allow_html=True
    )


def status_badge(status):
    classes = {
        "Open": "status-open",
        "In Progress": "status-progress",
        "Resolved": "status-resolved"
    }

    css_class = classes.get(status, "status-open")

    return (
        f'<span class="status-pill {css_class}">'
        f'{html.escape(status)}</span>'
    )


def show_flash_message():
    if st.session_state.flash_message:
        st.success(st.session_state.flash_message)
        st.session_state.flash_message = None


def ticket_dataframe(tickets):
    if not tickets:
        return pd.DataFrame()

    df = pd.DataFrame(tickets)

    column_names = {
        "id": "Ticket ID",
        "title": "Issue Title",
        "description": "Description",
        "category": "Category",
        "priority": "Priority",
        "status": "Status",
        "created_at": "Created At"
    }

    df = df.rename(columns=column_names)

    return df


def count_values(tickets, field, order=None):
    counts = {}

    for ticket in tickets:
        value = ticket.get(field, "Unknown")
        counts[value] = counts.get(value, 0) + 1

    if order:
        return pd.DataFrame({
            "Category": order,
            "Tickets": [
                counts.get(item, 0)
                for item in order
            ]
        }).set_index("Category")

    return pd.DataFrame(
        [
            {"Category": key, "Tickets": value}
            for key, value in sorted(counts.items())
        ]
    ).set_index("Category")


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand-logo">
            <span>◈</span> ResolveAI
        </div>
        <div class="brand-subtitle">
            INTELLIGENT IT OPERATIONS
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "AI Assistant",
            "Quick Diagnosis",
            "Ticket Management"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("SYSTEM STACK")

    st.markdown(
        """
        <div class="sidebar-footer">
            ◉ &nbsp; Llama 3.2 (1B)<br>
            ◉ &nbsp; Ollama Local Runtime<br>
            ◉ &nbsp; SQLite Database<br>
            ◉ &nbsp; Streamlit Framework
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    if page == "AI Assistant":

        if st.button(
    "Clear Conversation",
    use_container_width=True
):
               st.session_state.messages = []
    st.session_state.ticket_draft = None
    st.session_state.ticket_draft_source = None
    st.rerun()
    st.caption("ResolveAI · Midnight Pro")


# =====================================
# OVERVIEW DASHBOARD
# =====================================


if page == "Overview":

    page_header(
        "Operations Center",
        "Service Desk Overview",
        "Live incident monitoring and support analytics"
    )

    stats = get_ticket_stats()
    tickets = get_tickets()

    # Compact welcome banner
    st.markdown("""
    <div class="hero-panel">
        <div class="eyebrow">◉ SYSTEM OVERVIEW</div>
        <h2>IT Operations Command Center</h2>
        <p>
            Monitor service desk performance,
            incident priorities, and resolution activity.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # KPI cards
    a, b, c, d = st.columns(4)

    with a:
        st.metric("Total Incidents", stats["total"])

    with b:
        st.metric("Open Incidents", stats["open"])

    with c:
        st.metric("In Progress", stats["in_progress"])

    with d:
        st.metric("Resolved", stats["resolved"])

    total = stats["total"]
    resolved = stats["resolved"]

    resolution_rate = (
        resolved / total * 100 if total else 0
    )

    st.write("")

    # Performance section
    with st.container(border=True):
        st.markdown("#### Resolution Performance")

        left, right = st.columns([1, 3])

        with left:
            st.metric(
                "Resolution Rate",
                f"{resolution_rate:.1f}%"
            )

        with right:
            st.caption(
                f"{resolved} of {total} tickets resolved"
            )
            st.progress(resolution_rate / 100)

    st.write("")

    # Analytics
    if tickets:

        left, right = st.columns(2, gap="medium")

        with left:
            with st.container(border=True):
                st.markdown("#### Incident Status")

                status_df = count_values(
                    tickets,
                    "status",
                    ["Open", "In Progress", "Resolved"]
                )

                st.bar_chart(
                    status_df,
                    color="#22D3EE",
                    horizontal=True,
                    height=260
                )

        with right:
            with st.container(border=True):
                st.markdown("#### Priority Distribution")

                priority_df = count_values(
                    tickets,
                    "priority",
                    ["Low", "Medium", "High", "Critical"]
                )

                st.bar_chart(
                    priority_df,
                    color="#818CF8",
                    horizontal=True,
                    height=260
                )

        with st.container(border=True):
            st.markdown("#### Incidents by Category")

            category_df = count_values(
                tickets,
                "category"
            )

            st.bar_chart(
                category_df,
                color="#34D399",
                horizontal=True,
                height=280
            )

        # Recent activity
        st.markdown("#### Recent Incidents")

        recent_df = ticket_dataframe(tickets[:5])

        columns = [
            "Ticket ID",
            "Issue Title",
            "Category",
            "Priority",
            "Status",
            "Created At"
        ]

        st.dataframe(
            recent_df[columns],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No incidents recorded yet. "
            "Create a support ticket to see analytics."
        )
# =====================================
# AI ASSISTANT + TICKET GENERATION
# =====================================

elif page == "AI Assistant":

    page_header(
        "AI Support Workspace",
        "AI Troubleshooting Assistant",
        "Diagnose technical issues and generate "
        "support tickets with local AI."
    )

    st.markdown("""
    <div class="hero-panel">
        <div class="eyebrow">◉ AI SERVICE DESK</div>
        <h2>Intelligent Troubleshooting</h2>
        <p>
            Describe an IT issue, receive troubleshooting
            guidance, and create a support ticket.
        </p>
    </div>
    """, unsafe_allow_html=True)

    show_flash_message()

    # ---------------------------------
    # DISPLAY CONVERSATION
    # ---------------------------------

    if not st.session_state.messages:
        st.info(
            "Start by describing a technical issue "
            "in the chat box below."
        )

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # ---------------------------------
    # CHAT INPUT
    # ---------------------------------

    prompt = st.chat_input(
        "Describe your technical issue..."
    )

    if prompt and prompt.strip():

        # Invalidate any draft from the previous
        # conversation state.
        st.session_state.ticket_draft = None
        st.session_state.ticket_draft_source = None

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner(
                "ResolveAI is analyzing your issue..."
            ):

                try:
                    response = ask_ai(
                        history=st.session_state.messages
                    )

                except Exception as error:
                    st.error(
                        f"AI connection failed: {error}"
                    )

                else:
                    st.markdown(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

    # ---------------------------------
    # AI TICKET GENERATION
    # ---------------------------------

    st.divider()
    section_heading("AI-Assisted Incident Creation")

    st.caption(
        "Generate a ticket draft from your conversation. "
        "No ticket is saved until you approve it."
    )

    has_user_message = any(
        message["role"] == "user"
        for message in st.session_state.messages
    )

    if st.button(
        "✦ Generate Support Ticket",
        type="primary",
        use_container_width=True,
        disabled=not has_user_message
    ):

        with st.spinner(
            "AI is preparing your support ticket..."
        ):

            try:
                draft = generate_ticket(
                    st.session_state.messages
                )

            except Exception as error:
                st.error(
                    f"Ticket generation failed: {error}"
                )

            else:
                st.session_state.ticket_draft = draft

                # Record the current conversation length
                st.session_state.ticket_draft_source = len(
                    st.session_state.messages
                )

                st.success(
                    "Ticket draft generated. "
                    "Review the details below."
                )

    # ---------------------------------
    # TICKET PREVIEW AND APPROVAL
    # ---------------------------------

    draft = st.session_state.ticket_draft

    if draft is not None:

        st.write("")
        section_heading("Review AI-Generated Ticket")

        st.info(
            "The AI may misclassify the issue or priority. "
            "Check all fields before creating the ticket."
        )

        with st.form(
            "ai_ticket_approval_form"
        ):

            title = st.text_input(
                "Incident Title",
                value=draft["title"]
            )

            description = st.text_area(
                "Incident Description",
                value=draft["description"],
                height=150
            )

            left, right = st.columns(2)

            categories = [
                "Network",
                "Hardware",
                "Software",
                "Printer",
                "Security",
                "Other"
            ]

            priorities = [
                "Low",
                "Medium",
                "High",
                "Critical"
            ]

            with left:
                category = st.selectbox(
                    "Category",
                    categories,
                    index=categories.index(
                        draft["category"]
                    )
                )

            with right:
                priority = st.selectbox(
                    "Priority",
                    priorities,
                    index=priorities.index(
                        draft["priority"]
                    )
                )

            st.caption(
                "Approval creates a new ticket in SQLite."
            )

            approve = st.form_submit_button(
                "✓ Approve & Create Ticket",
                type="primary",
                use_container_width=True
            )

            if approve:

                if not title.strip() or not description.strip():
                    st.warning(
                        "Title and description are required."
                    )

                elif (
                    st.session_state.ticket_draft_source
                    != len(st.session_state.messages)
                ):
                    st.error(
                        "The conversation has changed. "
                        "Generate a fresh ticket draft."
                    )

                else:

                    try:
                        ticket_id = create_ticket(
                            title.strip(),
                            description.strip(),
                            category,
                            priority
                        )

                    except Exception as error:
                        st.error(
                            f"Unable to save ticket: {error}"
                        )

                    else:
                        st.session_state.ticket_draft = None
                        st.session_state.ticket_draft_source = None

                        st.session_state.flash_message = (
                            f"Support ticket INC-{ticket_id:04d} "
                            "created successfully."
                        )

                        st.rerun()

        if st.button(
            "Discard Ticket Draft",
            use_container_width=True
        ):
            st.session_state.ticket_draft = None
            st.session_state.ticket_draft_source = None
            st.rerun()


# =====================================
# TICKET MANAGEMENT
# =====================================

elif page == "Ticket Management":

    page_header(
        "Incident Management",
        "Support Ticket Center",
        "Create, organize, and track IT support "
        "incidents throughout their lifecycle."
    )

    show_flash_message()

    tickets = get_tickets()

    # TICKET SUMMARY
    total_tickets = len(tickets)

    open_count = sum(
        ticket["status"] == "Open"
        for ticket in tickets
    )

    progress_count = sum(
        ticket["status"] == "In Progress"
        for ticket in tickets
    )

    resolved_count = sum(
        ticket["status"] == "Resolved"
        for ticket in tickets
    )

    a, b, c, d = st.columns(4)

    with a:
        st.metric("Total Tickets", total_tickets)

    with b:
        st.metric("Open", open_count)

    with c:
        st.metric("In Progress", progress_count)

    with d:
        st.metric("Resolved", resolved_count)

    st.write("")

    tab1, tab2 = st.tabs([
        "＋ Create Incident",
        "▤ Manage Incidents"
    ])

    # ---------------------------------
    # CREATE INCIDENT
    # ---------------------------------

    with tab1:

        st.write("")
        section_heading("New Support Request")

        st.caption(
            "Complete the incident details below."
        )

        with st.form(
            "create_incident_form",
            clear_on_submit=True
        ):

            title = st.text_input(
                "Incident Title",
                placeholder="Example: Unable to connect to Wi-Fi"
            )

            description = st.text_area(
                "Incident Description",
                placeholder=(
                    "Describe the problem, symptoms, "
                    "and troubleshooting already attempted."
                ),
                height=150
            )

            left, right = st.columns(2)

            with left:
                category = st.selectbox(
                    "Incident Category",
                    [
                        "Network",
                        "Hardware",
                        "Software",
                        "Printer",
                        "Security",
                        "Other"
                    ]
                )

            with right:
                priority = st.selectbox(
                    "Priority",
                    [
                        "Low",
                        "Medium",
                        "High",
                        "Critical"
                    ],
                    index=1
                )

            submitted = st.form_submit_button(
                "Create Support Ticket",
                type="primary",
                use_container_width=True
            )

            if submitted:

                if not title.strip() or not description.strip():

                    st.warning(
                        "Title and description are required."
                    )

                else:

                    ticket_id = create_ticket(
                        title.strip(),
                        description.strip(),
                        category,
                        priority
                    )

                    st.success(
                        f"Incident #{ticket_id} "
                        "created successfully."
                    )

    # ---------------------------------
    # MANAGE INCIDENTS
    # ---------------------------------

    with tab2:

        st.write("")
        section_heading("Incident Queue")

        if not tickets:

            st.info(
                "No incidents recorded. "
                "Create a ticket to get started."
            )

        else:

            # SEARCH AND FILTER
            search_col, status_col, priority_col = (
                st.columns([2, 1, 1])
            )

            with search_col:
                search = st.text_input(
                    "Search Tickets",
                    placeholder="Search by title, ID, or category..."
                )

            with status_col:
                status_filter = st.selectbox(
                    "Status",
                    [
                        "All",
                        "Open",
                        "In Progress",
                        "Resolved"
                    ]
                )

            with priority_col:
                priority_filter = st.selectbox(
                    "Priority",
                    [
                        "All",
                        "Low",
                        "Medium",
                        "High",
                        "Critical"
                    ]
                )

            filtered = []

            for ticket in tickets:

                search_text = (
                    f"{ticket['id']} "
                    f"{ticket['title']} "
                    f"{ticket['category']} "
                    f"{ticket['description']}"
                ).lower()

                matches_search = (
                    search.lower().strip() in search_text
                )

                matches_status = (
                    status_filter == "All"
                    or ticket["status"] == status_filter
                )

                matches_priority = (
                    priority_filter == "All"
                    or ticket["priority"] == priority_filter
                )

                if (
                    matches_search
                    and matches_status
                    and matches_priority
                ):
                    filtered.append(ticket)

            st.caption(
                f"Showing {len(filtered)} of "
                f"{len(tickets)} incidents"
            )

            if filtered:

                df = ticket_dataframe(filtered)

                display_columns = [
                    "Ticket ID",
                    "Issue Title",
                    "Category",
                    "Priority",
                    "Status",
                    "Created At"
                ]

                st.dataframe(
                    df[display_columns],
                    use_container_width=True,
                    hide_index=True
                )

                st.divider()
                section_heading("Incident Details")

                ticket_ids = [
                    ticket["id"]
                    for ticket in filtered
                ]

                selected_id = st.selectbox(
                    "Select Incident",
                    ticket_ids,
                    format_func=lambda ticket_id: (
                        f"INC-{ticket_id:04d}"
                    )
                )

                selected_ticket = next(
                    ticket
                    for ticket in filtered
                    if ticket["id"] == selected_id
                )

                with st.container(border=True):

                    left, right = st.columns([3, 1])

                    with left:
                        st.markdown(
                            f"### INC-{selected_id:04d}"
                        )

                        st.markdown(
                            f"**{selected_ticket['title']}**"
                        )

                    with right:
                        st.markdown(
                            status_badge(
                                selected_ticket["status"]
                            ),
                            unsafe_allow_html=True
                        )

                    st.divider()

                    st.markdown("**Description**")

                    st.write(
                        selected_ticket["description"]
                    )

                    a, b, c = st.columns(3)

                    with a:
                        st.caption("CATEGORY")
                        st.write(
                            selected_ticket["category"]
                        )

                    with b:
                        st.caption("PRIORITY")
                        st.write(
                            selected_ticket["priority"]
                        )

                    with c:
                        st.caption("CREATED")
                        st.write(
                            selected_ticket["created_at"]
                        )

                st.write("")
                section_heading("Update Incident")

                statuses = [
                    "Open",
                    "In Progress",
                    "Resolved"
                ]

                with st.form(
                    f"status_form_{selected_id}"
                ):

                    new_status = st.selectbox(
                        "Incident Status",
                        statuses,
                        index=statuses.index(
                            selected_ticket["status"]
                        )
                    )

                    update_clicked = (
                        st.form_submit_button(
                            "Save Status Changes",
                            type="primary",
                            use_container_width=True
                        )
                    )

                    if update_clicked:

                        updated = update_ticket_status(
                            selected_id,
                            new_status
                        )

                        if updated:

                            st.session_state.flash_message = (
                                f"Incident INC-{selected_id:04d} "
                                f"updated to {new_status}."
                            )

                            st.rerun()

                        else:
                            st.error(
                                "Incident could not be updated."
                            )

            else:
                st.info(
                    "No incidents match your filters."
                )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "◈ ResolveAI  |  Midnight Pro  |  "
    "AI-Powered IT Operations & Incident Management"
)
