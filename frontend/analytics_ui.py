import streamlit as st
from datetime import datetime, timedelta
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

API_URL = "http://localhost:8000"

# Page configuration
st.set_page_config(
    page_title="Expense Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    /* Main background gradient */
    .stApp {
        background: linear-gradient(135deg, #EEF2FF 0%, #FFFFFF 50%, #FAF5FF 100%);
    }

    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Main container styling */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }

    /* Header styling */
    .dashboard-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 2rem;
    }

    .header-icon {
        background: linear-gradient(135deg, #6366F1, #9333EA);
        width: 60px;
        height: 60px;
        border-radius: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        box-shadow: 0 10px 25px rgba(99, 102, 241, 0.3);
    }

    .header-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1F2937;
        margin: 0;
    }

    .header-subtitle {
        color: #6B7280;
        font-size: 1rem;
        margin: 0;
    }

    /* Stats card */
    .stats-card {
        background: white;
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E5E7EB;
        text-align: center;
        transition: all 0.3s ease;
    }

    .stats-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
    }

    .stats-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }

    .stats-label {
        font-size: 0.9rem;
        color: #6B7280;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .stats-value {
        font-size: 2rem;
        font-weight: 800;
        color: #1F2937;
    }

    /* Chart container */
    .chart-container {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E5E7EB;
        margin-bottom: 1.5rem;
    }

    .chart-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1F2937;
        margin-bottom: 1.5rem;
    }

    /* Date selector card */
    .date-card {
        background: white;
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E5E7EB;
        margin-bottom: 2rem;
    }

    /* Input field styling */
    .stDateInput > div > div > input {
        border-radius: 12px !important;
        border: 2px solid #E5E7EB !important;
        padding: 0.75rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }

    .stDateInput > label {
        font-weight: 700 !important;
        color: #374151 !important;
        font-size: 1rem !important;
    }

    /* Button styling */
    .stButton > button {
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        border: none !important;
        width: 100%;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #6366F1, #9333EA) !important;
        color: white !important;
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4) !important;
    }

    .stButton > button[kind="primary"]:hover {
        box-shadow: 0 12px 35px rgba(99, 102, 241, 0.5) !important;
        transform: translateY(-2px) !important;
    }

    /* Table styling */
    .dataframe {
        border-radius: 12px !important;
        overflow: hidden;
        font-size: 1rem !important;
    }

    .dataframe thead tr th {
        background: linear-gradient(135deg, #6366F1, #9333EA) !important;
        color: white !important;
        font-weight: 700 !important;
        padding: 1rem !important;
    }

    .dataframe tbody tr td {
        padding: 1rem !important;
        border-bottom: 1px solid #E5E7EB !important;
    }

    .dataframe tbody tr:hover {
        background-color: #F9FAFB !important;
    }

    /* Success/Error messages */
    .stSuccess, .stError, .stWarning, .stInfo {
        border-radius: 12px !important;
        padding: 1rem !important;
        font-weight: 600 !important;
    }

    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 800 !important;
    }
</style>
""", unsafe_allow_html=True)


def analytics_tab():
    # Header
    st.markdown("""
        <div class="dashboard-header">
            <div class="header-icon">📊</div>
            <div>
                <h1 class="header-title">Expense Analytics</h1>
                <p class="header-subtitle">Visualize your spending patterns and insights</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Date Selection Card
    st.markdown('<div class="date-card">', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([2, 2, 1])

    with col1:
        # Default to last 30 days
        default_start = datetime.now().date() - timedelta(days=30)
        start_date = st.date_input(
            "📅 Start Date",
            value=default_start,
            max_value=datetime.now().date()
        )

    with col2:
        end_date = st.date_input(
            "📅 End Date",
            value=datetime.now().date(),
            max_value=datetime.now().date()
        )

    with col3:
        st.write("")  # Spacer
        st.write("")  # Spacer
        analyze_btn = st.button("🔍 Analyze", type="primary", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Quick date range buttons
    col_q1, col_q2, col_q3, col_q4 = st.columns(4)

    quick_ranges = {
        "Last 7 Days": 7,
        "Last 30 Days": 30,
        "Last 90 Days": 90,
        "This Year": (datetime.now() - datetime(datetime.now().year, 1, 1)).days
    }

    if col_q1.button("📆 Last 7 Days", use_container_width=True):
        st.session_state.start_date = datetime.now().date() - timedelta(days=7)
        st.session_state.end_date = datetime.now().date()
        st.rerun()

    if col_q2.button("📆 Last 30 Days", use_container_width=True):
        st.session_state.start_date = datetime.now().date() - timedelta(days=30)
        st.session_state.end_date = datetime.now().date()
        st.rerun()

    if col_q3.button("📆 Last 90 Days", use_container_width=True):
        st.session_state.start_date = datetime.now().date() - timedelta(days=90)
        st.session_state.end_date = datetime.now().date()
        st.rerun()

    if col_q4.button("📆 This Year", use_container_width=True):
        st.session_state.start_date = datetime(datetime.now().year, 1, 1).date()
        st.session_state.end_date = datetime.now().date()
        st.rerun()

    # Validate dates
    if start_date > end_date:
        st.error("❌ Start date must be before end date!")
        return

    # Fetch and display analytics
    if analyze_btn or 'last_analytics_data' in st.session_state:

        if analyze_btn:
            payload = {
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d")
            }

            with st.spinner("🔄 Fetching analytics data..."):
                try:
                    response = requests.post(f"{API_URL}/analytics/", json=payload)

                    if response.status_code != 200:
                        st.error(f"❌ API Error: {response.status_code} - {response.text}")
                        return

                    response_data = response.json()

                    if not response_data:
                        st.warning("⚠️ No expense data found for the selected date range.")
                        return

                    # Store in session state
                    st.session_state.last_analytics_data = response_data
                    st.session_state.last_date_range = (start_date, end_date)

                except Exception as e:
                    st.error(f"❌ Failed to fetch analytics: {str(e)}")
                    return

        # Use stored data
        response_data = st.session_state.last_analytics_data
        stored_start, stored_end = st.session_state.last_date_range

        # Prepare data
        categories = list(response_data.keys())
        totals = [response_data[cat]["total"] for cat in categories]
        percentages = [response_data[cat]["percentage"] for cat in categories]

        # Calculate summary statistics
        total_expenses = sum(totals)
        avg_daily = total_expenses / ((stored_end - stored_start).days + 1)
        num_categories = len([t for t in totals if t > 0])
        max_category = categories[totals.index(max(totals))] if totals else "N/A"

        # Summary Statistics Cards
        st.markdown("### 📈 Summary Statistics")
        col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)

        with col_stat1:
            st.markdown(f"""
                <div class="stats-card">
                    <div class="stats-icon">💰</div>
                    <div class="stats-label">Total Expenses</div>
                    <div class="stats-value">₹{total_expenses:.2f}</div>
                </div>
            """, unsafe_allow_html=True)

        with col_stat2:
            st.markdown(f"""
                <div class="stats-card">
                    <div class="stats-icon">📊</div>
                    <div class="stats-label">Daily Average</div>
                    <div class="stats-value">₹{avg_daily:.2f}</div>
                </div>
            """, unsafe_allow_html=True)

        with col_stat3:
            st.markdown(f"""
                <div class="stats-card">
                    <div class="stats-icon">🏷️</div>
                    <div class="stats-label">Categories Used</div>
                    <div class="stats-value">{num_categories}</div>
                </div>
            """, unsafe_allow_html=True)

        with col_stat4:
            st.markdown(f"""
                <div class="stats-card">
                    <div class="stats-icon">🔥</div>
                    <div class="stats-label">Top Category</div>
                    <div class="stats-value" style="font-size: 1.5rem;">{max_category}</div>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Create DataFrame
        df = pd.DataFrame({
            "Category": categories,
            "Total": totals,
            "Percentage": percentages
        })
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        # Category emoji mapping
        category_emojis = {
            "Rent": "🏠",
            "Food": "🍕",
            "Shopping": "🛍️",
            "Entertainment": "🎬",
            "Other": "📌"
        }

        # Charts Section - Bar Chart (Full Width)
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📊 Spending by Category (Bar Chart)</div>', unsafe_allow_html=True)

        # Create modern bar chart with Plotly
        fig_bar = go.Figure(data=[
            go.Bar(
                x=df_sorted["Category"],
                y=df_sorted["Total"],
                text=df_sorted["Total"].apply(lambda x: f"₹{x:.2f}"),
                textposition='auto',
                marker=dict(
                    color=df_sorted["Percentage"],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Percentage")
                ),
                hovertemplate='<b>%{x}</b><br>Amount: ₹%{y:.2f}<br>Percentage: %{marker.color:.1f}%<extra></extra>'
            )
        ])

        fig_bar.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14, color='white'),
            xaxis=dict(
                title=dict(text="Category", font=dict(size=16, color='white')),
                tickfont=dict(size=14, color='white'),
                gridcolor='rgba(255,255,255,0.1)',
                showgrid=False
            ),
            yaxis=dict(
                title=dict(text="Amount (₹)", font=dict(size=16, color='white')),
                tickfont=dict(size=14, color='white'),
                gridcolor='rgba(255,255,255,0.1)'
            ),
            height=450,
            margin=dict(l=60, r=60, t=40, b=80)
        )

        st.plotly_chart(fig_bar, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Pie Chart (Full Width Below Bar Chart)
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">🥧 Spending Distribution (Pie Chart)</div>', unsafe_allow_html=True)

        # Create modern pie chart with Plotly - better colors and contrast
        colors = ['#6366F1', '#9333EA', '#EC4899', '#F59E0B', '#10B981']

        fig_pie = go.Figure(data=[
            go.Pie(
                labels=df_sorted["Category"],
                values=df_sorted["Total"],
                hole=0.35,
                marker=dict(
                    colors=colors,
                    line=dict(color='white', width=4)  # Thicker white borders
                ),
                textposition='outside',  # Place text outside the pie
                textinfo='label+percent',
                textfont=dict(size=18, color='white', family='Arial Black'),  # White text for visibility
                insidetextorientation='radial',
                pull=[0.08] * len(df_sorted),  # More separation between slices
                hovertemplate='<b>%{label}</b><br>Amount: ₹%{value:.2f}<br>Percentage: %{percent}<extra></extra>'
            )
        ])

        fig_pie.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=16, color='#1F2937', family='Arial'),
            showlegend=True,
            legend=dict(
                orientation="h",  # Horizontal legend below chart
                yanchor="top",
                y=-0.15,
                xanchor="center",
                x=0.5,
                font=dict(size=16, color='#1F2937', family='Arial Black'),
                bgcolor='rgba(255,255,255,0.95)',
                bordercolor='#6366F1',
                borderwidth=2
            ),
            height=550,
            margin=dict(l=100, r=100, t=40, b=120)  # More space for labels and legend
        )

        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Detailed breakdown chart (horizontal bar)
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">💳 Detailed Category Breakdown</div>', unsafe_allow_html=True)

        fig_horizontal = go.Figure(data=[
            go.Bar(
                y=df_sorted["Category"],
                x=df_sorted["Percentage"],
                orientation='h',
                text=df_sorted.apply(lambda row: f"₹{row['Total']:.2f} ({row['Percentage']:.1f}%)", axis=1),
                textposition='auto',
                marker=dict(
                    color=['#6366F1', '#9333EA', '#EC4899', '#F59E0B', '#10B981'][:len(df_sorted)],
                ),
                hovertemplate='<b>%{y}</b><br>Percentage: %{x:.1f}%<extra></extra>'
            )
        ])

        fig_horizontal.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12, color='white'),
            xaxis=dict(
                title=dict(text="Percentage of Total (%)", font=dict(size=14, color='white')),
                tickfont=dict(size=12, color='white'),
                gridcolor='rgba(255,255,255,0.1)',
                range=[0, 100]
            ),
            yaxis=dict(
                title="",
                tickfont=dict(size=12, color='white'),
                gridcolor='rgba(0,0,0,0)'
            ),
            height=300,
            margin=dict(l=40, r=40, t=40, b=40)
        )

        st.plotly_chart(fig_horizontal, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Data Table
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title">📋 Detailed Expense Table</div>', unsafe_allow_html=True)

        # Add emoji to categories in table
        df_display = df_sorted.copy()
        df_display["Category"] = df_display["Category"].apply(
            lambda x: f"{category_emojis.get(x, '📌')} {x}"
        )
        df_display["Total"] = df_display["Total"].apply(lambda x: f"₹{x:.2f}")
        df_display["Percentage"] = df_display["Percentage"].apply(lambda x: f"{x:.2f}%")

        # Display with custom styling
        st.dataframe(
            df_display,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Category": st.column_config.TextColumn("Category", width="medium"),
                "Total": st.column_config.TextColumn("Total Amount", width="medium"),
                "Percentage": st.column_config.TextColumn("% of Total", width="medium"),
            }
        )

        st.markdown('</div>', unsafe_allow_html=True)


# Run the function
if __name__ == "__main__":
    analytics_tab()