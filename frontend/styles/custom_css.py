
def get_custom_css():

    return """
    /* =========================================
    GLOBAL APPLICATION STYLE
    ========================================= */

    .stApp {
        background: linear-gradient(
            135deg,
            #F5F7FC 0%,
            #EEF3FC 100%
        );
        color: #172033;
        font-family: -apple-system, BlinkMacSystemFont,
                    "Segoe UI", sans-serif;
    }

    /* Main content spacing */
    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    /* =========================================
    APPLICATION HEADER
    ========================================= */

    .app-header {
        display: flex;
        align-items: center;
        gap: 16px;
        padding: 20px 24px;
        margin-bottom: 25px;
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        box-shadow: 0 8px 30px rgba(31, 45, 80, 0.06);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
    }

    .app-header-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 54px;
        height: 54px;
        border-radius: 16px;
        background: linear-gradient(135deg, #2563EB, #60A5FA);
        font-size: 28px;
    }

    .app-header h2 {
        margin: 0;
        padding: 0;
        color: #172033;
        font-size: 23px;
        font-weight: 700;
    }

    .app-header p {
        margin: 4px 0 0 0;
        color: #64748B;
        font-size: 13px;
    }

    /* =========================================
    SIDEBAR
    ========================================= */

    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.88);
        border-right: 1px solid #E5EAF3;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 2rem;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #172033;
        font-weight: 700;
    }

    [data-testid="stSidebar"] label {
        color: #475569;
        font-weight: 500;
    }

    /* =========================================
    HEADINGS AND TEXT
    ========================================= */

    h1, h2, h3 {
        color: #172033;
        letter-spacing: -0.4px;
    }

    p {
        color: #475569;
        line-height: 1.65;
    }

    /* =========================================
       METRIC CARDS
    ========================================= */

    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.85);
        border: 1px solid #E5EAF3;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 5px 18px rgba(31, 45, 80, 0.04);
    }

    [data-testid="stMetricLabel"] {
        color: #64748B;
        font-size: 14px;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #172033;
        font-size: 28px;
        font-weight: 700;
    }

    /* =========================================
       INPUTS AND SELECT BOXES
    ========================================= */

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background: #FFFFFF;
        border-radius: 10px;
        border-color: #DCE3EF;
    }

    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {
        border-color: #2563EB;
        box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.12);
    }

    /* =========================================
       BUTTONS
    ========================================= */

    .stButton > button,
    .stFormSubmitButton > button {
        border: none;
        border-radius: 10px;
        padding: 9px 18px;
        background: linear-gradient(135deg, #2563EB, #3B82F6);
        color: white;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        background: linear-gradient(135deg, #1D4ED8, #2563EB);
        color: white;
        box-shadow: 0 5px 15px rgba(37, 99, 235, 0.2);
        transform: translateY(-1px);
    }

    /* =========================================
       DATAFRAMES AND TABLES
    ========================================= */

    [data-testid="stDataFrame"] {
        background: #FFFFFF;
        border: 1px solid #E5EAF3;
        border-radius: 12px;
        overflow: hidden;
    }

    /* =========================================
       FORMS AND ALERTS
    ========================================= */

    [data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.85);
        border: 1px solid #E5EAF3;
        border-radius: 16px;
        padding: 22px;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    /* =========================================
       CHART CONTAINERS
    ========================================= */

    [data-testid="stPlotlyChart"],
    [data-testid="stArrowVegaLiteChart"] {
        background: rgba(255, 255, 255, 0.85);
        border: 1px solid #E5EAF3;
        border-radius: 14px;
        padding: 8px;
    }

    /* =========================================
       DIVIDERS
    ========================================= */

    hr {
        border-color: #E5EAF3;
    }

    /* =========================================
       RESPONSIVE DESIGN
    ========================================= */

    @media (max-width: 768px) {

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .app-header {
            padding: 16px;
        }

        .app-header h2 {
            font-size: 19px;
        }

        .app-header p {
            font-size: 12px;
        }
    }
    """
