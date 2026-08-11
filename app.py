from pathlib import Path
import pandas as pd
import streamlit as st

APP_TITLE = "Maine Policy Theme Explorer"
DATA_FILE = Path(__file__).parent / "Chapter5_Policy_Theme_Map_Enhanced_POC.xlsx"
SHEET_NAME = "Policy_Theme_Map_POC"

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .block-container {
        max-width: 1500px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }
    .hero {
        padding: 1.25rem 1.4rem;
        border: 1px solid rgba(49,51,63,.18);
        border-radius: 16px;
        margin-bottom: 1rem;
        background: linear-gradient(
            135deg,
            rgba(31,78,121,.10),
            rgba(31,78,121,.02)
        );
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 750;
        margin-bottom: .25rem;
    }
    .hero-subtitle {
        opacity: .82;
        font-size: 1rem;
    }
    .theme-card {
        border: 1px solid rgba(49,51,63,.17);
        border-radius: 14px;
        padding: 1rem 1.05rem;
        margin-bottom: .8rem;
        background: rgba(250,250,250,.55);
    }
    .theme-title {
        font-weight: 750;
        font-size: 1.06rem;
    }
    .theme-meta {
        margin-top: .35rem;
        font-size: .90rem;
        opacity: .83;
    }
    .theme-summary {
        margin-top: .55rem;
        line-height: 1.45;
    }
    .badge {
        display:inline-block;
        border-radius:999px;
        padding:.15rem .55rem;
        margin-right:.3rem;
        margin-bottom:.2rem;
        font-size:.78rem;
        font-weight:700;
        border:1px solid rgba(49,51,63,.17);
        background: rgba(31,78,121,.08);
    }
    div[data-testid="stMetric"] {
        border:1px solid rgba(49,51,63,.14);
        padding:.6rem .8rem;
        border-radius:12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {DATA_FILE.name}. "
            "Place the workbook in the same folder as app.py."
        )

    df = pd.read_excel(
        DATA_FILE,
        sheet_name=SHEET_NAME,
        engine="openpyxl",
    ).fillna("")

    required = [
        "Chapter",
        "Chapter Title",
        "Statute",
        "Statute Title",
        "Primary Theme",
        "Secondary Theme",
        "Plain Language Summary",
        "Why It Exists",
    ]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(
            "The workbook is missing required columns: "
            + ", ".join(missing)
        )

    return df


def unique_values(frame, column):
    if column not in frame.columns:
        return []
    return sorted(
        {
            str(value).strip()
            for value in frame[column]
            if str(value).strip()
        },
        key=str.casefold,
    )


def text_value(row, column):
    if column not in row.index:
        return ""
    value = str(row[column]).strip()
    return "" if value.lower() == "nan" else value


def theme_card(row):
    statute = text_value(row, "Statute")
    title = text_value(row, "Statute Title")
    primary = text_value(row, "Primary Theme")
    secondary = text_value(row, "Secondary Theme")
    preview = (
        text_value(row, "Explorer Preview")
        or text_value(row, "Plain Language Summary")
    )

    st.markdown(
        f"""
        <div class="theme-card">
          <div class="theme-title">{statute} — {title}</div>
          <div class="theme-meta">
            <span class="badge">{primary}</span>
            <span class="badge">{secondary}</span>
          </div>
          <div class="theme-summary">{preview}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


try:
    df = load_data()
except Exception as exc:
    st.error("The Policy Theme Explorer could not load the workbook.")
    st.exception(exc)
    st.stop()


DEFAULTS = {
    "search_text": "",
    "primary_filter": "All primary themes",
    "secondary_filter": "All secondary themes",
    "chapter_filter": "All chapters",
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_filters():
    for key, value in DEFAULTS.items():
        st.session_state[key] = value


def preset_finance():
    reset_filters()
    st.session_state["primary_filter"] = "Finance & Funding"


def preset_student_success():
    reset_filters()
    st.session_state["primary_filter"] = "Student Success"


def preset_reporting():
    reset_filters()
    st.session_state["search_text"] = "reporting"


def preset_consumer_protection():
    reset_filters()
    st.session_state["search_text"] = "consumer protection"


st.markdown(
    """
    <div class="hero">
      <div class="hero-title">🗂️ Maine Policy Theme Explorer</div>
      <div class="hero-subtitle">
        Explore Maine higher education statutes by policy theme,
        plain-language purpose, and related statutes.
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("About this proof of concept"):
    st.write(
        "This application reads the enhanced Policy Theme Map workbook. "
        "Its core navigation focuses on Layer 1 (Primary Theme) and "
        "Layer 2 (Secondary Theme), while also displaying supporting "
        "tertiary/quaternary themes and tags when available. "
        "The workbook is read-only."
    )


st.markdown("### Start with a policy question")

q1, q2, q3, q4 = st.columns(4)

with q1:
    st.button(
        "Show finance & funding",
        use_container_width=True,
        on_click=preset_finance,
    )

with q2:
    st.button(
        "Show student success",
        use_container_width=True,
        on_click=preset_student_success,
    )

with q3:
    st.button(
        "Find reporting statutes",
        use_container_width=True,
        on_click=preset_reporting,
    )

with q4:
    st.button(
        "Find consumer protection",
        use_container_width=True,
        on_click=preset_consumer_protection,
    )


st.sidebar.header("Explore by theme")

st.sidebar.text_input(
    "Search",
    key="search_text",
    placeholder="e.g., finance, transcripts, equity",
)

primary_options = (
    ["All primary themes"]
    + unique_values(df, "Primary Theme")
)
if st.session_state.primary_filter not in primary_options:
    st.session_state.primary_filter = "All primary themes"

st.sidebar.selectbox(
    "Layer 1 — Primary Theme",
    primary_options,
    key="primary_filter",
)

if st.session_state.primary_filter == "All primary themes":
    secondary_source = df
else:
    secondary_source = df[
        df["Primary Theme"].astype(str)
        == st.session_state.primary_filter
    ]

secondary_options = (
    ["All secondary themes"]
    + unique_values(secondary_source, "Secondary Theme")
)

if st.session_state.secondary_filter not in secondary_options:
    st.session_state.secondary_filter = "All secondary themes"

st.sidebar.selectbox(
    "Layer 2 — Secondary Theme",
    secondary_options,
    key="secondary_filter",
)

chapter_labels = sorted(
    {
        f"{str(row['Chapter']).strip()} — {str(row['Chapter Title']).strip()}"
        for _, row in df.iterrows()
        if str(row["Chapter"]).strip()
    },
    key=str.casefold,
)

chapter_options = ["All chapters"] + chapter_labels

if st.session_state.chapter_filter not in chapter_options:
    st.session_state.chapter_filter = "All chapters"

st.sidebar.selectbox(
    "Chapter",
    chapter_options,
    key="chapter_filter",
)

st.sidebar.button(
    "Reset all filters",
    use_container_width=True,
    on_click=reset_filters,
)


filtered = df.copy()

if st.session_state.search_text.strip():
    terms = [
        term.casefold()
        for term in st.session_state.search_text.split()
        if term.strip()
    ]

    searchable_columns = [
        column
        for column in [
            "Chapter",
            "Chapter Title",
            "Statute",
            "Statute Title",
            "Primary Theme",
            "Secondary Theme",
            "Tertiary Theme",
            "Quaternary Theme",
            "Plain Language Summary",
            "Why It Exists",
            "Theme Tags",
            "Tag 1",
            "Tag 2",
            "Tag 3",
            "Tag 4",
            "Tag 5",
            "Explorer Preview",
        ]
        if column in filtered.columns
    ]

    searchable = (
        filtered[searchable_columns]
        .astype(str)
        .agg(" ".join, axis=1)
        .str.casefold()
    )

    mask = pd.Series(True, index=filtered.index)

    for term in terms:
        mask &= searchable.str.contains(term, regex=False)

    filtered = filtered[mask]


if st.session_state.primary_filter != "All primary themes":
    filtered = filtered[
        filtered["Primary Theme"].astype(str)
        == st.session_state.primary_filter
    ]


if st.session_state.secondary_filter != "All secondary themes":
    filtered = filtered[
        filtered["Secondary Theme"].astype(str)
        == st.session_state.secondary_filter
    ]


if st.session_state.chapter_filter != "All chapters":
    chapter_number = st.session_state.chapter_filter.split(" — ", 1)[0]
    filtered = filtered[
        filtered["Chapter"].astype(str).str.strip()
        == chapter_number
    ]


c1, c2, c3, c4 = st.columns(4)

c1.metric("Matching statutes", len(filtered))

c2.metric(
    "Primary themes",
    filtered["Primary Theme"]
    .astype(str)
    .str.strip()
    .replace("", pd.NA)
    .dropna()
    .nunique(),
)

c3.metric(
    "Secondary themes",
    filtered["Secondary Theme"]
    .astype(str)
    .str.strip()
    .replace("", pd.NA)
    .dropna()
    .nunique(),
)

c4.metric(
    "Chapters",
    filtered["Chapter"]
    .astype(str)
    .str.strip()
    .replace("", pd.NA)
    .dropna()
    .nunique(),
)


tab_explore, tab_related, tab_overview = st.tabs(
    [
        "Explore statutes",
        "Related statutes",
        "Theme overview",
    ]
)


with tab_explore:
    st.subheader("Matching statutes")

    if filtered.empty:
        st.info("No statutes match the current filters.")

    else:
        for _, row in filtered.iterrows():
            theme_card(row)

        st.download_button(
            "Download filtered results as CSV",
            data=filtered.to_csv(index=False).encode("utf-8"),
            file_name="policy_theme_explorer_filtered_results.csv",
            mime="text/csv",
        )

        st.markdown("### Inspect a statute")

        record_labels = [
            f"{row['Statute']} — {row['Statute Title']}"
            for _, row in filtered.iterrows()
        ]

        selected_label = st.selectbox(
            "Choose a statute",
            record_labels,
            key="selected_theme_record",
        )

        row = filtered.iloc[
            record_labels.index(selected_label)
        ]

        left, right = st.columns(2)

        with left:
            st.markdown("#### Statute")
            st.markdown(
                f"**Chapter:** "
                f"{text_value(row, 'Chapter')} — "
                f"{text_value(row, 'Chapter Title')}"
            )
            st.markdown(
                f"**Citation:** {text_value(row, 'Statute')}"
            )
            st.markdown(
                f"**Title:** {text_value(row, 'Statute Title')}"
            )

            st.markdown("#### Layer 1 and Layer 2")
            st.markdown(
                f"**Primary theme:** "
                f"{text_value(row, 'Primary Theme')}"
            )
            st.markdown(
                f"**Secondary theme:** "
                f"{text_value(row, 'Secondary Theme')}"
            )

        with right:
            tertiary = text_value(row, "Tertiary Theme")
            quaternary = text_value(row, "Quaternary Theme")
            tags = text_value(row, "Theme Tags")

            if tertiary or quaternary or tags:
                st.markdown("#### Additional classification")
                if tertiary:
                    st.markdown(
                        f"**Tertiary theme:** {tertiary}"
                    )
                if quaternary:
                    st.markdown(
                        f"**Quaternary theme:** {quaternary}"
                    )
                if tags:
                    st.markdown(
                        f"**Theme tags:** {tags}"
                    )

        st.markdown("#### Plain-language summary")
        st.info(
            text_value(row, "Plain Language Summary")
            or "No summary available."
        )

        st.markdown("#### Why it exists")
        st.success(
            text_value(row, "Why It Exists")
            or "No purpose statement available."
        )


with tab_related:
    st.subheader("Related statutes")

    labels = [
        f"{row['Statute']} — {row['Statute Title']}"
        for _, row in df.iterrows()
    ]

    selected_label = st.selectbox(
        "Choose a statute to find related statutes",
        labels,
        key="related_theme_record",
    )

    selected_row = df.iloc[
        labels.index(selected_label)
    ]

    selected_primary = text_value(
        selected_row,
        "Primary Theme",
    )
    selected_secondary = text_value(
        selected_row,
        "Secondary Theme",
    )

    selected_tags = {
        tag.strip().casefold()
        for tag in str(
            text_value(selected_row, "Theme Tags")
        ).replace(";", ",").split(",")
        if tag.strip()
    }

    def related_score(candidate):
        if candidate.name == selected_row.name:
            return -1

        score = 0

        if (
            text_value(candidate, "Primary Theme")
            == selected_primary
        ):
            score += 3

        if (
            text_value(candidate, "Secondary Theme")
            == selected_secondary
        ):
            score += 4

        candidate_tags = {
            tag.strip().casefold()
            for tag in str(
                text_value(candidate, "Theme Tags")
            ).replace(";", ",").split(",")
            if tag.strip()
        }

        score += len(
            selected_tags.intersection(candidate_tags)
        )

        return score

    scored = [
        (related_score(candidate), candidate)
        for _, candidate in df.iterrows()
    ]

    scored = [
        (score, candidate)
        for score, candidate in scored
        if score > 0
    ]

    scored.sort(
        key=lambda item: (
            -item[0],
            text_value(item[1], "Statute").casefold(),
        )
    )

    st.markdown(
        f"**Selected:** {selected_label}"
    )
    st.caption(
        f"{selected_primary} → {selected_secondary}"
    )

    if not scored:
        st.info(
            "No related statutes were found in this proof of concept."
        )
    else:
        for score, candidate in scored:
            st.markdown(
                f"**{text_value(candidate, 'Statute')} — "
                f"{text_value(candidate, 'Statute Title')}**"
            )
            st.caption(
                f"{text_value(candidate, 'Primary Theme')} → "
                f"{text_value(candidate, 'Secondary Theme')} "
                f"• Relatedness score: {score}"
            )
            st.write(
                text_value(candidate, "Explorer Preview")
                or text_value(
                    candidate,
                    "Plain Language Summary",
                )
            )
            st.divider()


with tab_overview:
    st.subheader("Theme overview")

    primary_counts = (
        df["Primary Theme"]
        .astype(str)
        .replace("", "Unclassified")
        .value_counts()
        .rename_axis("Primary theme")
        .reset_index(name="Statutes")
    )

    st.markdown("#### Layer 1 — Primary themes")
    st.dataframe(
        primary_counts,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown(
        "#### Layer 1 → Layer 2 structure"
    )

    grouped = (
        df.groupby(
            ["Primary Theme", "Secondary Theme"],
            dropna=False,
        )
        .size()
        .reset_index(name="Statutes")
        .sort_values(
            ["Primary Theme", "Secondary Theme"]
        )
    )

    st.dataframe(
        grouped,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("#### Theme vocabulary")

    vocabulary_file = DATA_FILE

    try:
        vocabulary = pd.read_excel(
            vocabulary_file,
            sheet_name="Theme_Vocabulary",
            engine="openpyxl",
        ).fillna("")

        st.dataframe(
            vocabulary,
            use_container_width=True,
            hide_index=True,
        )
    except Exception:
        st.caption(
            "Theme vocabulary worksheet was not available."
        )


st.divider()

st.caption(
    "Research prototype • "
    "Source: Chapter5_Policy_Theme_Map_Enhanced_POC.xlsx "
    "• Read-only • Not legal advice"
)
