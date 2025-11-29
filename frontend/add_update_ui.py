import streamlit as st
from datetime import datetime
import requests

API_URL = "http://localhost:8000"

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
        max-width: 1200px;
    }

    /* Header styling */
    .main-header {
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

    /* Date and total card */
    .top-card {
        background: white;
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E5E7EB;
        margin-bottom: 1.5rem;
    }

    .total-box {
        background: linear-gradient(135deg, #6366F1, #9333EA);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4);
    }

    .total-label {
        font-size: 0.9rem;
        opacity: 0.95;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }

    .total-amount {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
    }

    /* Expense card styling */
    .expense-card {
        background: white;
        padding: 1.8rem;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E5E7EB;
        margin-bottom: 1.2rem;
        transition: all 0.3s ease;
    }

    .expense-card:hover {
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
        transform: translateY(-2px);
    }

    .expense-number {
        background: linear-gradient(135deg, #E0E7FF, #EDE9FE);
        width: 45px;
        height: 45px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        color: #6366F1;
        font-size: 1.2rem;
        margin-bottom: 1rem;
    }

    /* Input field styling */
    .stNumberInput > div > div > input,
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select {
        border-radius: 12px !important;
        border: 2px solid #E5E7EB !important;
        padding: 0.75rem !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
    }

    .stNumberInput > div > div > input:focus,
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    }

    /* Label styling */
    .stNumberInput > label,
    .stTextInput > label,
    .stSelectbox > label {
        font-weight: 700 !important;
        color: #374151 !important;
        font-size: 0.9rem !important;
        margin-bottom: 0.5rem !important;
    }

    /* Button styling */
    .stButton > button {
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        border: none !important;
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

    .stButton > button[kind="secondary"] {
        background: linear-gradient(135deg, #EEF2FF, #FAF5FF) !important;
        color: #6366F1 !important;
        border: 2px solid #C7D2FE !important;
    }

    /* Category legend */
    .category-legend {
        background: white;
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E5E7EB;
        margin-top: 2rem;
    }

    .category-item {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.6rem 1.2rem;
        background: #F9FAFB;
        border-radius: 10px;
        margin: 0.3rem;
        font-weight: 600;
        color: #374151;
    }

    /* Date input styling */
    .stDateInput > div > div > input {
        border-radius: 12px !important;
        border: 2px solid #E5E7EB !important;
        padding: 0.75rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }

    /* Success/Error messages */
    .stSuccess, .stError {
        border-radius: 12px !important;
        padding: 1rem !important;
        font-weight: 600 !important;
    }

    /* Remove number input arrows */
    input[type=number]::-webkit-inner-spin-button,
    input[type=number]::-webkit-outer-spin-button {
        -webkit-appearance: none;
        margin: 0;
    }

    input[type=number] {
        -moz-appearance: textfield;
    }
</style>
""", unsafe_allow_html=True)


def add_update_tab():
    # Header
    st.markdown("""
        <div class="main-header">
            <div class="header-icon">💰</div>
            <div>
                <h1 class="header-title">Expense Tracker</h1>
                <p class="header-subtitle">Track your daily expenses with ease</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Date selector and total in one card
    st.markdown('<div class="top-card">', unsafe_allow_html=True)

    col_date, col_total = st.columns([2, 1])

    with col_date:
        st.markdown("### 📅 Select Date")
        selected_date = st.date_input(
            "Date",
            datetime.now().date(),
            label_visibility="collapsed"
        )

    # Fetch existing expenses
    try:
        response = requests.get(f"{API_URL}/expenses/{selected_date}")
        if response.status_code == 200:
            existing_expenses = response.json()
        else:
            existing_expenses = []
    except:
        st.warning("⚠️ Could not connect to backend. Using empty expense list.")
        existing_expenses = []

    categories = {
        "Rent": "🏠",
        "Food": "🍕",
        "Shopping": "🛍️",
        "Entertainment": "🎬",
        "Other": "📌"
    }

    # Initialize session state for expenses if not exists
    if f'expenses_{selected_date}' not in st.session_state:
        if existing_expenses:
            st.session_state[f'expenses_{selected_date}'] = existing_expenses
        else:
            st.session_state[f'expenses_{selected_date}'] = []

    expenses_data = st.session_state[f'expenses_{selected_date}']

    # Calculate total
    total = sum(exp.get('amount', 0) for exp in expenses_data)

    with col_total:
        st.markdown(f"""
            <div class="total-box">
                <div class="total-label">📈 Total Expenses</div>
                <div class="total-amount">₹{total:.2f}</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Determine number of rows
    num_rows = max(5, len(expenses_data))

    # Expense entries
    expenses = []

    for i in range(num_rows):
        st.markdown('<div class="expense-card">', unsafe_allow_html=True)

        # Expense number badge
        st.markdown(f'<div class="expense-number">{i + 1}</div>', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        # Pre-fill if exists
        if i < len(expenses_data):
            default_amount = expenses_data[i].get('amount', 0.0)
            default_category = expenses_data[i].get("category", "Food")
            default_notes = expenses_data[i].get("notes", "")
        else:
            default_amount = 0.0
            default_category = "Food"
            default_notes = ""

        with col1:
            amount = st.number_input(
                "💵 Amount",
                min_value=0.0,
                step=1.0,
                value=float(default_amount),
                key=f"amount_{i}_{selected_date}",
                help="Enter the expense amount"
            )

        with col2:
            # Create options with emojis
            category_options = [f"{icon} {name}" for name, icon in categories.items()]
            default_display = f"{categories[default_category]} {default_category}"

            category_display = st.selectbox(
                "🏷️ Category",
                options=category_options,
                index=category_options.index(default_display),
                key=f"category_{i}_{selected_date}",
                help="Select expense category"
            )
            # Extract just the category name
            category = category_display.split(" ", 1)[1]

        with col3:
            notes = st.text_input(
                "📝 Notes",
                value=default_notes,
                key=f"notes_{i}_{selected_date}",
                placeholder="Add description...",
                help="Optional description"
            )

        if amount > 0:
            expenses.append({
                'amount': amount,
                'category': category,
                'notes': notes
            })

        st.markdown('</div>', unsafe_allow_html=True)

    # Action buttons
    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        if st.button("➕ Add More Rows", key="add_rows", use_container_width=True, type="secondary"):
            # Add 3 empty entries to session state
            st.session_state[f'expenses_{selected_date}'].extend([
                {'amount': 0, 'category': 'Food', 'notes': ''}
                for _ in range(3)
            ])
            st.rerun()

    with col_btn2:
        if st.button("💾 Save Expenses", key="save", use_container_width=True, type="primary"):
            filtered_expenses = [e for e in expenses if e['amount'] > 0]

            try:
                response = requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expenses)
                if response.status_code == 200:
                    st.session_state[f'expenses_{selected_date}'] = filtered_expenses
                    st.success("✅ Expenses saved successfully!")
                    st.balloons()
                else:
                    st.error("❌ Failed to save expenses. Please try again.")
            except Exception as e:
                st.error(f"❌ Error connecting to backend: {str(e)}")

    # Category legend
    st.markdown('<div class="category-legend">', unsafe_allow_html=True)
    st.markdown("### 📊 Category Guide")

    legend_html = '<div style="margin-top: 1rem;">'
    for name, icon in categories.items():
        legend_html += f'<span class="category-item">{icon} {name}</span>'
    legend_html += '</div>'

    st.markdown(legend_html, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)