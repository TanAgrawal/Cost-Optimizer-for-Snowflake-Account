import streamlit as st
from snowflake.snowpark import Session
import os
import pandas as pd
import numpy as np
import altair as alt
import plotly.express as px
from streamlit_ace import st_ace 
from streamlit_option_menu import option_menu
from streamlit_lottie import st_lottie
import requests
import json
from datetime import datetime, timedelta
from streamlit_extras.stylable_container import stylable_container
from collections import defaultdict
from PIL import Image
import base64
from io import BytesIO
import snowflake.connector

# Setup connection
connection_parameters = {
    "account": "DASUHGF-EX21033",
    "user": "tan",
    "password": "WelcomeTA@2025",
    "role": "ACCOUNTADMIN",
    "warehouse": "COMPUTE_WH",
    "database": "MY_DATABASE",
    "schema": "MY_SCHEMA"
}

# [connections.my_example_connection]
# account = "DASUHGF-EX21033"
# user = "TAN"
# authenticator = "externalbrowser"
# role = "ACCOUNTADMIN"
# warehouse = "<none selected>"
# database = "<none selected>"
# schema = "<none selected>"

# Create a Snowpark session
session = Session.builder.configs(connection_parameters).create()

# Load Lottie animation
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_animation = load_lottieurl("https://assets2.lottiefiles.com/packages/lf20_49rdyysj.json")

# Set page config with wide layout
st.set_page_config(page_title="Snowflake Cost Optimizer", layout="wide", page_icon="❄️")

# Function to convert PIL Image to base64 string
def image_to_base64(img_path):
    img = Image.open(img_path)
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()


import streamlit as st


st.markdown("""
<style>
/* Canvas White Background with Soft Blue Flow */
.stApp {
    background: linear-gradient(120deg, #ffffff, #f5faff, #ffffff); /* Canvas white and soft blue */
    background-size: 300% 300%;
    animation: gentleFlow 25s ease-in-out infinite;
    overflow-x: hidden;
}

/* Gentle flowing animation */
@keyframes gentleFlow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
</style>
""", unsafe_allow_html=True)


# Custom CSS with Slide-In, Scroll Effects, Tooltips, and more
st.markdown("""
    <style>
        /* Main background 
        .stApp {
            background-color: orange;
            overflow-x: hidden;
        }
        */
            
            .blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(90px);
    opacity: 0.6;
    z-index: -1;
}

.blob1 {
    width: 300px;
    height: 300px;
    background: #FFE3D3;
    top: 100px;
    left: 50px;
}

.blob2 {
    width: 250px;
    height: 250px;
    background: #D4C4FF;
    top: 200px;
    right: 100px;
}

.blob3 {
    width: 350px;
    height: 350px;
    background: #B3F3F6;
    bottom: 50px;
    left: 100px;
}

        /* Animation for the sliding effect from right to left */
        @keyframes slideFromRight {
            0% { transform: translateX(100%); opacity: 0; }
            100% { transform: translateX(0); opacity: 1; }
        }

        /* Scroll reveal effect */
        @keyframes revealOnScroll {
            0% { opacity: 0; transform: translateY(50px); }
            100% { opacity: 1; transform: translateY(0); }
        }

        /* Navigation Bar Styling */
        .st-emotion-cache-6qob1r {
            background-color: white !important;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05) !important;
            padding: 16px 40px !important;
        }
        
        /* Hero Section */
        .hero {
            padding: 80px;
            background-color: #00B4F0;
            color: white;
            text-align: center;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            position: relative;
            z-index: 10;
            margin-bottom: 40px;
            border-radius: 0 0 20px 20px;
        }

        .hero-text {
            max-width: 700px;
            animation: slideFromRight 1s ease-out;
        }

        .hero h1 {
            font-size: 60px;
            font-weight: 800;
            margin-bottom: 20px;
        }

        .highlight {
            color: white;
        }

        .subtext {
            font-size: 20px;
            margin: 20px 0 30px 0;
        }

        .cta-button {
            background-color: white;
            color: #00B4F0;
            font-weight: bold;
            padding: 10px 20px;
            border-radius: 30px;
            margin: 0 10px;
            text-decoration: none;
            transition: transform 0.3s;
            display: inline-block;
        }

        .cta-button:hover {
            transform: scale(1.05);
            color: #00B4F0;
        }

        .featured {
            display: inline-block;
            background-color: #d9f0ff;
            color: #005d85;
            padding: 8px 16px;
            border-radius: 8px;
            font-weight: bold;
            margin-top: 40px;
            margin-bottom: 10px;
        }

        /* Card Hover Effects */
        .card {
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s, box-shadow 0.3s;
            margin-bottom: 20px;
        }

        .card:hover {
            transform: scale(1.05);
            box-shadow: 0 8px 12px rgba(0, 0, 0, 0.2);
        }

        /* Tooltip Styling */
        .tooltip {
            position: relative;
            display: inline-block;
            cursor: pointer;
        }

        .tooltip .tooltip-text {
            visibility: hidden;
            width: 120px;
            background-color: #555;
            color: #fff;
            text-align: center;
            border-radius: 6px;
            padding: 5px 0;
            position: absolute;
            z-index: 1;
            bottom: 100%;
            left: 50%;
            margin-left: -60px;
            opacity: 0;
            transition: opacity 0.3s;
        }

        .tooltip:hover .tooltip-text {
            visibility: visible;
            opacity: 1;
        }

        
        /* Custom metric boxes */
        .metric-box {
            background-color: #9966CC;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 20px;
            transition: transform 0.3s;
        }

        .metric-box:hover {
            transform: translateY(-5px);
        }

        .metric-title {
            font-size: 16px;
            color: white;
            margin-bottom: 10px;
        }

        .metric-value {
            font-size: 28px;
            font-weight: bold;
            color: #00B4F0;
        }

        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #f1f1f1;
        }

        ::-webkit-scrollbar-thumb {
            background: #00B4F0;
            border-radius: 4px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #008fc5;
        }
    </style>
""", unsafe_allow_html=True)
col1,col2 = st.columns([7,3])
with col1:
# Hero Section
    st.markdown("""
        <div class="hero">
            <div class="hero-text">
                <div class="featured">COST OPTIMIZATION DASHBOARD</div>
                <h1>SNOWFLAKE <span class="highlight">COST OPTIMIZER</span></h1>
                <div class="subtext">
                    Monitor, analyze, and optimize your Snowflake usage to reduce costs and improve performance.
                </div>
                <a class="cta-button" href="#main-content">EXPLORE DASHBOARD</a>
            </div>
            <div class="lottie-container">
    """, unsafe_allow_html=True)
with col2:
        st_lottie(lottie_animation,speed=1, width= 350, height= 490, key="ai-top-right")



#--------------------------------- content ---------------------------------------------------

st.markdown("""
    <style>
      .section-header1 {
        text-align: center;
        margin: 60px 0 40px;
        font-family: sans-serif;
      }
      .section-header1 .label {
        font-size: 0.9rem;
        color: #555;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 8px;
      }
      .section-header1 .title {
        font-size: 2.5rem;
        font-weight: 800;
        line-height: 1.1;
        margin-bottom: 16px;
      }
      .section-header1 .title .highlight {
        color: #00B4F0;  /* Snowflake blue */
      }
      .section-header1 .subtitle {
        font-size: 1rem;
        color: #333;
        max-width: 800px;
        margin: 0 auto;
        line-height: 1.6;
      }
    </style>

    <div class="section-header1">
      <div class="label">Our Customers</div>
      <div class="title">
        <span class="highlight">LEADING COMPANIES</span><br>
        LEAD WITH SNOWFLAKE
      </div>
      <div class="subtitle">
        Across the world and across industries, organizations are using the Snowflake AI Data Cloud
        to collaborate with data, build data applications and pull ahead of their competitors.
      </div>
    </div>
""", unsafe_allow_html=True)

#------------------------------------------- flexs ---------------------------------------------
col1,col2,col3 = st.columns(3)
with col1:
    cortex_card_colored_html = """
    <style>
    .card-container {
        display: flex;
        justify-content: center;
        margin-top: 20px;
    }
    .card1 {
        width: 400px;          /* Reduced width */
        height: 480px;
        border: 1px solid #ddd;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        background-color: white;
        font-family: 'Segoe UI', sans-serif;
    }
    .card-header1 {
        height: 150px;       /* Increased height */
        background-color: #1f7ebc; /* Snowflake blue */
        display: flex;
        align-items: center;
        padding-left: 20px;
        color: white;
        font-size: 26px;     /* Slightly bigger font */
        font-weight: bold;
    }
    .card-body1 {
        padding: 25px 20px;
        font-size: 18px;

    }
    .card-title1 {
        font-size: 18px;
        margin-bottom: 12px;
        color: #333;
        line-height: 1.5;
    }
    .card-link1 {
        color: #1f77b4;
        text-decoration: none;
        font-weight: bold;
        font-size: 18px;
    }
    .card-link1:hover {
        text-decoration: underline;
    }
    </style>

    <div class="card-container">
        <div class="card1">
            <div class="card-header1">
                Netlink
            </div>
            <div class="card-body1">
                <div class="card-title1">Netlink is a group of passionate technology professionals, delivering customer-centric solutions for over two decades. With technology at our core and customers in our hearts, we believe in achieving organizational scalability with innovation, workflow optimization, and digital transformation.</div>
                <a class="card-link1" href="https://netlink.com/">Explore Netlink Site →</a>
            </div>
        </div>
    </div>
    """

    st.markdown(cortex_card_colored_html, unsafe_allow_html=True)

 #-----flex 2-------------------------------------------
with col2:
    cortex_card_colored_html = """
    <style>
    .card-container {
        display: flex;
        justify-content: center;
        margin-top: 20px;
    }
    .card1 {
        width: 400px;   
        height: 500px;     
        border: 1px solid #ddd;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        background-color: white;
        font-family: 'Segoe UI', sans-serif;
    }
    .card-header1 {
        height: 150px;       /* Increased height */
        background-color: #1f7ebc; /* Snowflake blue */
        display: flex;
        align-items: center;
        padding-left: 20px;
        color: white;
        font-size: 26px;     /* Slightly bigger font */
        font-weight: bold;
    }
    .card-body1 {
        padding: 25px 20px;

    }
    .card-title1 {
        font-size: 18px;
        margin-bottom: 12px;
        color: #333;
        line-height: 1.5;
    }
    .card-link1 {
        color: #1f77b4;
        text-decoration: none;
        font-weight: bold;
    }
    .card-link1:hover {
        text-decoration: underline;
    }
    </style>

    <div class="card-container">
        <div class="card1">
            <div class="card-header1">
                Snowflake
            </div>
            <div class="card-body1">
                <div class="card-title1">Snowflake is a cloud-based data platform built for performance, scalability, and simplicity. It supports data warehousing, data lakes, and data sharing—all with near-infinite scalability and seamless performance.</div>
                <a class="card-link1" href="https://www.snowflake.com/en/">Visit Snowflake Site→</a>
            </div>
        </div>
    </div>
    """

    st.markdown(cortex_card_colored_html, unsafe_allow_html=True)

 #----------------- flex 3 ----------------------------------------------
with col3:
    cortex_card_colored_html = """
    <style>
    .card-container {
        display: flex;
        justify-content: center;
        margin-top: 20px;
    }
    .card1 {
        width: 400px;
        height: 500px;
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        background: linear-gradient(135deg, #e7f3fc, #f5fbff);
        font-family: 'Segoe UI', sans-serif;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .card1:hover {
        transform: translateY(-8px);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
    }
    .card-header1 {
        height: 160px;
        background: linear-gradient(135deg, #1f7ebc, #48a9e6);
        display: flex;
        align-items: center;
        padding-left: 24px;
        color: white;
        font-size: 28px;
        font-weight: bold;
        letter-spacing: 0.5px;
    }
    .card-body1 {
        padding: 24px 20px;
        font-size: 18px;
        color: #333;
    }
    .card-title1 {
        font-size: 18px;
        line-height: 1.6;
        margin-bottom: 20px;
    }
    .card-link1 {
    display: inline-block;
    padding: 10px 18px;
    background-color: black;
    color: white !important;  /* Force white text */
    text-decoration: none;
    border-radius: 8px;
    font-size: 16px;
    font-weight: 600;
    transition: background-color 0.3s ease;
    }

    .card-link1:hover {
        background-color: #166aa3;
    }
    </style>

    <div class="card-container">
        <div class="card1">
            <div class="card-header1">
                Snowflake Cortex
            </div>
            <div class="card-body1">
                <div class="card-title1">
                    Snowflake Cortex is a fully managed machine learning and AI service that enables users to build, deploy, and run predictive models directly inside Snowflake using SQL and pre-trained models.
                </div>
                <a class="card-link1" href="https://docs.snowflake.com/en/user-guide/snowflake-cortex/llm-functions" target="_blank">
                    Explore Cortex on Snowflake →
                </a>
            </div>
        </div>
    </div>
    """

    st.markdown(cortex_card_colored_html, unsafe_allow_html=True)

st.divider()

import streamlit as st
import pandas as pd
import plotly.express as px

# ---- Functions ---- #
def format_credit(credits):
    return f"{credits:.1f}"

def format_credit1(cost):
    return f"{cost:.1f}"

def fetch_credit_data():
    return session.sql("""
        SELECT SUM(CREDITS_USED) AS CREDITS
        FROM SNOWFLAKE.ORGANIZATION_USAGE.METERING_DAILY_HISTORY;
    """).collect()

def fetch_credit_data1():
    return session.sql("""
        SELECT SUM(USAGE_IN_CURRENCY) AS COST_IN_CURRENCY
        FROM SNOWFLAKE.ORGANIZATION_USAGE.USAGE_IN_CURRENCY_DAILY;
    """).collect()

def fetch_daily_avg_credit():
    return session.sql("""
        SELECT ROUND(AVG(daily_credits), 2)
        FROM (
            SELECT TO_DATE(start_time) AS day, SUM(credits_used) AS daily_credits
            FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
            WHERE start_time >= DATEADD(day, -30, CURRENT_DATE)
            GROUP BY day
        )
    """).collect()

def fetch_snowflake_alerts():
    alerts = []

    df_idle = session.sql("""
        SELECT WAREHOUSE_NAME, MAX(START_TIME) AS LAST_ACTIVE
        FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
        WHERE END_TIME < CURRENT_TIMESTAMP()
        GROUP BY WAREHOUSE_NAME
        HAVING DATEDIFF('minute', MAX(START_TIME), CURRENT_TIMESTAMP()) > 45
        ORDER BY LAST_ACTIVE DESC
    """).to_pandas()
    
    for _, row in df_idle.iterrows():
        alerts.append(f"Warehouse {row['WAREHOUSE_NAME']} idle for 45+ mins")

    df_unused_tables = session.sql("""
        SELECT TABLE_NAME
        FROM SNOWFLAKE.ACCOUNT_USAGE.TABLES
        WHERE DELETED IS NULL
          AND LAST_ALTERED < DATEADD(day, -30, CURRENT_DATE())
          AND ROW_COUNT > 0
        ORDER BY LAST_ALTERED ASC
        LIMIT 5
    """).to_pandas()

    for _, row in df_unused_tables.iterrows():
        alerts.append(f"Unused table detected: {row['TABLE_NAME']}")

    df_spills = session.sql("""
        SELECT QUERY_ID
        FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
        WHERE START_TIME >= DATEADD(hour, -24, CURRENT_TIMESTAMP())
          AND (BYTES_SPILLED_TO_LOCAL_STORAGE > 0 OR ERROR_MESSAGE IS NOT NULL)
        ORDER BY START_TIME DESC
        LIMIT 5
    """).to_pandas()

    for _, row in df_spills.iterrows():
        if pd.notna(row['QUERY_ID']):
            alerts.append(f"Issue detected in query: {row['QUERY_ID']}")

    return alerts

# ---- Custom Styling ---- #
st.markdown("""
    <style>
        .metric-box {
            background: linear-gradient(145deg, #e6f3ff, #cfe8ff);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 12px rgba(0, 123, 255, 0.2);
            text-align: center;
            height: 100px;
        }
        .metric-title {
            font-size: 16px;
            color: #336699;
            font-weight: 600;
            margin-bottom: 6px;
        }
        .metric-value {
            font-size: 24px;
            font-weight: bold;
            color: #0099ff;
        }
        .alert-box {
            background-color: white;
            padding: 15px;
            border-radius: 10px;
            height: 200px;
            overflow-y: auto;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
    </style>
""", unsafe_allow_html=True)

# ---- Layout ---- #
col1, col2, col3 = st.columns(3)

# ---- Data Fetching ---- #
total_credits = fetch_credit_data()[0][0]
total_cost = fetch_credit_data1()[0][0]
avg_daily_credits = fetch_daily_avg_credit()[0][0]
alerts = fetch_snowflake_alerts()

# ---- Column 1: Credits + Alerts ---- #
with col1:
    st.markdown(f"""
        <div class="metric-box">
            <div class="metric-title">Total Credits Used</div>
            <div class="metric-value">{total_credits:,.2f}</div>
        </div>
    """, unsafe_allow_html=True)

    alert_items_html = "".join([f"<li>{alert}</li>" for alert in alerts]) if alerts else "<li>No recent alerts</li>"

    st.markdown(f"""
        <div class="alert-box">
            <h4 style='color: #004c99;'>Recent Alerts</h4>
            <ul style='margin-top: 10px; padding-left: 20px; font-size: 14px;'>
                {alert_items_html}
            </ul>
        </div>
    """, unsafe_allow_html=True)

# ---- Column 2: Cost + Pie Chart ---- #
with col2:
    st.markdown(f"""
        <div class="metric-box">
            <div class="metric-title">Total Cost in Currency</div>
            <div class="metric-value">${total_cost:,.2f}</div>
        </div>
    """, unsafe_allow_html=True)

    # Pie Chart
    pie_df = pd.DataFrame({
        'Metric': ['Total Credits Used', 'Total Cost in Currency', 'Avg Daily Credits'],
        'Value': [total_credits, total_cost, avg_daily_credits],
        'Label': [
            f"{format_credit(total_credits)} credits",
            f"${format_credit1(total_cost)}",
            f"{avg_daily_credits:.2f} credits/day"
        ]
    })

    fig = px.pie(
        pie_df,
        names='Metric',
        values='Value',
        hover_data=['Label'],
        color='Metric',
        color_discrete_map={
            'Total Credits Used': '#FF542E',
            'Total Cost in Currency': '#2EAFFF',
            'Avg Daily Credits': '#FFEA2E'
        }
    )

    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>%{customdata[0]}<extra></extra>',
        marker=dict(line=dict(color='#ffffff', width=2))
    )

    fig.update_layout(
        margin=dict(l=10, r=10, t=30, b=10),
        showlegend=False,
        height=270,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    

    st.plotly_chart(fig, use_container_width=False  )

# ---- Column 3: Avg Daily Credits ---- #
with col3:
    st.markdown(f"""
        <div class="metric-box">
            <div class="metric-title">Avg Daily Credits</div>
            <div class="metric-value">{avg_daily_credits:,.2f}</div>
        </div>
    """, unsafe_allow_html=True)


# Navigation Menu
with st.sidebar:

    st.markdown("""
    <style>
        /* Logo container */
        .sidebar-logo-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin: 20px 0 30px 0;
            padding-bottom: 20px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }

        /* Modern logo design */
        .sidebar-logo {
            width: 80px;
            height: 80px;
            background: linear-gradient(135deg, #0066ff 0%, #00aaff 100%);
            color: white;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: 'Poppins', sans-serif;
            font-weight: 700;
            font-size: 42px;
            box-shadow: 0 8px 24px rgba(0, 110, 255, 0.3);
            margin-bottom: 12px;
            transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
            position: relative;
            overflow: hidden;
        }

        /* Logo text/icon */
        .sidebar-logo-inner {
            position: relative;
            z-index: 2;
            transition: all 0.4s ease;
        }

        /* Shine effect */
        .sidebar-logo::after {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: linear-gradient(
                to bottom right,
                rgba(255, 255, 255, 0) 45%,
                rgba(255, 255, 255, 0.3) 50%,
                rgba(255, 255, 255, 0) 55%
            );
            transform: rotate(30deg);
            transition: all 0.6s ease;
        }

        /* Hover effects */
        .sidebar-logo:hover {
            transform: translateY(-3px) rotate(5deg);
            box-shadow: 0 12px 28px rgba(0, 110, 255, 0.4);
        }

        .sidebar-logo:hover::after {
            left: 100%;
        }

        .sidebar-logo:hover .sidebar-logo-inner {
            transform: scale(1.1);
        }

        /* App name text */
        .sidebar-app-name {
            font-family: 'Poppins', sans-serif;
            font-weight: 600;
            font-size: 16px;
            color: #00B4F0;
            letter-spacing: 0.5px;
            margin-top: 3px;
            text-align: center;
            
        }

        .sidebar-app-subtitle {
            font-family: 'Poppins', sans-serif;
            font-weight: 300;
            font-size: 12px;
            color: #00B4F0;
            margin-top: 2px;
            text-align: center;
        }
    </style>

    <div class="sidebar-logo-container">
        <div class="sidebar-logo">
            <div class="sidebar-logo-inner">$</div>
        </div>
        <div class="sidebar-app-name">COST OPTIMIZER</div>
        <div class="sidebar-app-subtitle">by Netlink</div>
    </div>
    """, unsafe_allow_html=True)

    # Primary nav
    selected_page = option_menu(
        menu_title=None,
        options=["Home", "Manage Access", "Account Details", "Settings", "Logout"],
        icons=["house-fill", "key-fill", "person-badge-fill", "gear-fill", "box-arrow-right"],
        menu_icon="cast",
        default_index=0,
        orientation="vertical",
        styles={
            "container": {"padding": "0!important", "background-color": "white"},
            "icon": {"color": "#00B4F0", "font-size": "16px"},
            "nav-link": {
                "font-size": "14px",
                "text-align": "left",
                "margin": "5px 0",
                "padding": "10px 15px",
                "--hover-color": "#f0f9ff",
            },
            "nav-link-selected": {
                "background-color": "#00B4F0",
                "color": "white",
            },
        }
    )

# Helper functions (keep your existing functions here)
def format_credit(credits):
    return f"{credits:.1f}"

def fetch_credit_data():
    query = """
    SELECT SUM(CREDITS_USED) AS CREDITS
    FROM SNOWFLAKE.ORGANIZATION_USAGE.METERING_DAILY_HISTORY;
    """
    return session.sql(query).collect()

def format_credit1(cost):
    return f"{cost:.1f}"

def fetch_credit_data1():
    query = """
    SELECT SUM(USAGE_IN_CURRENCY) AS COST_IN_CURRENCY
    FROM SNOWFLAKE.ORGANIZATION_USAGE.USAGE_IN_CURRENCY_DAILY;
    """
    return session.sql(query).collect()

def fetch_daily_credit_usage():
    query = """
    SELECT 
        TO_DATE(START_TIME) AS USAGE_DATE, 
        SUM(CREDITS_USED) AS CREDITS_USED
    FROM SNOWFLAKE.ACCOUNT_USAGE.METERING_HISTORY
    GROUP BY USAGE_DATE
    ORDER BY USAGE_DATE DESC;
    """
    data = session.sql(query).collect()
    df = pd.DataFrame(data, columns=["USAGE_DATE", "CREDITS_USED"])
    return df

def fetch_service_data():
    query = """
    SELECT 
        SERVICE_TYPE as USAGE_TYPE,
        SUM(CREDITS_USED) AS USAGE_IN_CURRENCY
    FROM SNOWFLAKE.ACCOUNT_USAGE.METERING_DAILY_HISTORY   
    WHERE USAGE_DATE >= DATEADD(DAY, -30, CURRENT_DATE)
    GROUP BY SERVICE_TYPE
    ORDER BY USAGE_IN_CURRENCY DESC;
    """
    return session.sql(query).to_pandas()

def fetch_warehouse_data():
    query = """
    SELECT 
        WAREHOUSE_NAME,
        SUM(CREDITS_USED) AS WAREHOUSE_CREDITS
    FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
    WHERE START_TIME >= DATEADD(DAY, -30, CURRENT_TIMESTAMP)
    AND WAREHOUSE_NAME NOT LIKE 'COMPUTE_SERVICE_WH_USER_TASKS_POOL_%'
    GROUP BY WAREHOUSE_NAME
    ORDER BY WAREHOUSE_CREDITS DESC;
    """
    return session.sql(query).to_pandas()

def fetch_spilled_bytes():
    query = """
    SELECT NAME,BYTES
    FROM SNOWFLAKE.ACCOUNT_USAGE.METERING_HISTORY
    WHERE START_TIME >= DATEADD(DAY, -30, CURRENT_TIMESTAMP) AND NAME IS NOT NULL
    ORDER BY BYTES DESC;
    """
    return session.sql(query).to_pandas()

def fetch_idle_time():
    query = """
    SELECT 
        WAREHOUSE_NAME, 
        ROUND(
            (SUM(CASE WHEN CREDITS_USED_COMPUTE = 0 
                  THEN DATEDIFF(SECOND, START_TIME, END_TIME) 
                  ELSE 0 END) 
            * 100.0) 
            / SUM(DATEDIFF(SECOND, START_TIME, END_TIME)), 2
        ) AS IDLE_TIME_PERCENTAGE
    FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
    GROUP BY WAREHOUSE_NAME
    ORDER BY IDLE_TIME_PERCENTAGE DESC;
    """
    return session.sql(query).to_pandas()

def fetch_query_execution_data():
    query = """
    SELECT 
        USER_NAME,
        COUNT(*) AS QUERIES_EXECUTED
    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
    WHERE 
        START_TIME >= DATEADD(DAY, -30, CURRENT_TIMESTAMP)
        AND USER_NAME NOT IN ('APP_USER', 'SERVICE_ACCOUNT')
        AND WAREHOUSE_NAME NOT LIKE 'COMPUTE_SERVICE_WH_USER_TASKS_POOL_%'
        AND DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
    GROUP BY USER_NAME
    ORDER BY QUERIES_EXECUTED DESC;
    """
    data = session.sql(query).collect()
    df = pd.DataFrame(data, columns=["USER_NAME", "QUERIES_EXECUTED"])
    return df

def fetch_query_execution_by_database():
    query = """
    SELECT 
        DATABASE_NAME, 
        COUNT(*) AS QUERIES_EXECUTED
    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
    WHERE START_TIME >= DATEADD(DAY, -30, CURRENT_DATE) AND DATABASE_NAME IS NOT NULL AND DATABASE_NAME NOT IN ('SNOWFLAKE')
    GROUP BY DATABASE_NAME
    ORDER BY QUERIES_EXECUTED DESC;
    """
    data = session.sql(query).collect()
    df = pd.DataFrame(data, columns=["DATABASE_NAME", "QUERIES_EXECUTED"])
    return df

def fetch_snowpipe_data():
    query = """
    SELECT 
        SUM(BYTES_INSERTED) AS TOTAL_BYTES,
        SUM(CREDITS_USED) AS TOTAL_CREDITS,
        SUM(FILES_INSERTED) AS TOTAL_FILES
    FROM SNOWFLAKE.ORGANIZATION_USAGE.PIPE_USAGE_HISTORY
    WHERE USAGE_DATE >= CURRENT_DATE - INTERVAL '30 days';
    """
    data = session.sql(query).collect()
    df = pd.DataFrame(data, columns=["TOTAL_BYTES", "TOTAL_CREDITS","TOTAL_FILES"])
    return df

def fetch_storage_data():
    query = """
    SELECT USAGE_DATE, ACCOUNT_NAME, CREDITS, AVERAGE_BYTES
    FROM SNOWFLAKE.ORGANIZATION_USAGE.STORAGE_DAILY_HISTORY
    WHERE USAGE_DATE >= CURRENT_DATE - 30   
    ORDER BY USAGE_DATE DESC;
    """
    data = session.sql(query).collect()
    df = pd.DataFrame(data, columns=["USAGE_DATE", "ACCOUNT_NAME", "CREDITS", "AVERAGE_BYTES"])
    return df 

def check_storage_wastage():
    query = """
    WITH StorageData AS (
    SELECT 
        IS_TRANSIENT,
        SUM(TIME_TRAVEL_BYTES + FAILSAFE_BYTES) AS WASTED_STORAGE
    FROM SNOWFLAKE.ACCOUNT_USAGE.TABLE_STORAGE_METRICS
    GROUP BY IS_TRANSIENT
    )
    SELECT 
    CASE WHEN IS_TRANSIENT = 'YES' THEN 'TRANSIENT' ELSE 'PERMANENT' END AS TABLE_TYPE,
    WASTED_STORAGE
    FROM StorageData; 
    """
    data = session.sql(query).collect()
    df = pd.DataFrame(data, columns=["TABLE_TYPE", "WASTED_STORAGE"])
    return df 

@st.fragment
def show_credit_usage_chart(session):
    """Standalone fragment that only reruns itself when interacted with"""
    with stylable_container(
            key="chart-card",
            css_styles="""
                {
                background: #1A1D24;
                padding: 2rem;
                border-radius: 20px;
                width: 1300px;
                margin: 2rem auto;
                box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                            0 6px 18px rgba(0,0,0,0.25);
                border: 1px solid rgba(255,255,255,0.1);
                overflow: hidden;
                position: relative;
                transition: all 0.3s ease;
                }
                .chart-card:hover {
                    transform: translateY(-5px);
                    box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                0 12px 24px rgba(0,0,0,0.3);
                    transition: transform 0.3s ease, box-shadow 0.3s ease;
                }
            """
    ):
        def fetch_credit_usage(time_range='daily'):
            today = datetime.now().date()
            
            if time_range == 'daily':
                start_date = today - timedelta(days=1)
            elif time_range == '7_days':
                start_date = today - timedelta(days=7)
            elif time_range == 'last_30_days':
                start_date = today - timedelta(days=30)
            elif time_range == '3_months':
                start_date = today - timedelta(days=90)
            elif time_range == '6_months':
                start_date = today - timedelta(days=180)
            else:
                raise ValueError("Invalid time_range value.")

            query = f"""
            SELECT 
                TO_DATE(START_TIME) AS USAGE_DATE, 
                SUM(CREDITS_USED) AS CREDITS_USED
            FROM SNOWFLAKE.ACCOUNT_USAGE.METERING_HISTORY
            WHERE START_TIME >= '{start_date}'
            GROUP BY USAGE_DATE
            ORDER BY USAGE_DATE DESC;
            """
            
            data = session.sql(query).collect()
            df = pd.DataFrame(data, columns=["USAGE_DATE", "CREDITS_USED"])
            df["USAGE_DATE"] = pd.to_datetime(df["USAGE_DATE"]).dt.strftime("%d-%b-%Y")
            return df

        # Time range selection
        with st.expander(" Time Range Selector", expanded=True):
            col1, col2, col3, col4, col5 = st.columns(5)
            with col1: daily = st.button('Daily', key='daily')
            with col2: seven_days = st.button('7 Days', key='7_days')
            with col3: thirty_days = st.button('Last 30 Days', key='last_30_days')
            with col4: three_months = st.button('3 Months', key='3_months')
            with col5: six_months = st.button('6 Months', key='6_months')

        # Determine selected time range
        selected_time_range = 'daily'  # Default
        if daily: selected_time_range = 'daily'
        elif seven_days: selected_time_range = '7_days'
        elif thirty_days: selected_time_range = 'last_30_days'
        elif three_months: selected_time_range = '3_months'
        elif six_months: selected_time_range = '6_months'

        st.markdown(
            f"<span style='color: white;'>Selected time range: {selected_time_range.replace('_', ' ').title()}</span>",
            unsafe_allow_html=True
        )

        # Display chart
        df = fetch_credit_usage(selected_time_range)
        if not df.empty:
            df["CREDITS_USED"] = df["CREDITS_USED"].astype(float).round(1)
            
            base = alt.Chart(df).encode(
                x=alt.X("USAGE_DATE:N", title="Date", axis=alt.Axis(labelAngle=-45, grid=False)),
                y=alt.Y("CREDITS_USED:Q", scale=alt.Scale(domain=[0, df["CREDITS_USED"].max()*1.2])),
                tooltip=[alt.Tooltip("USAGE_DATE", title="Date"), 
                        alt.Tooltip("CREDITS_USED", title="Credits Used", format=".1f")]
            ).properties(title=f"Snowflake Credit Usage ({selected_time_range})")
            
            area = base.mark_area(
                line={'color': '#4B9CD3'},
                color=alt.Gradient(
                    gradient='linear',
                    stops=[alt.GradientStop(color='#4B9CD3', offset=0),
                        alt.GradientStop(color='#1E3A8A', offset=1)],
                    x1=1, x2=1, y1=1, y2=0
                ),
                opacity=0.3
            )
            
            line = base.mark_line(
                point=alt.OverlayMarkDef(color='#FFA726', size=40, stroke='#4B9CD3', strokeWidth=2),
                color='#4B9CD3',
                strokeWidth=3
            )
            
            chart = (area + line).configure(
                background='transparent'
            ).configure_view(
                fill='#1A1D24',
                stroke='transparent',
                cornerRadius=20,
            ).configure_title(
                fontSize=20, color='#E0E0E0', font='Segoe UI', anchor='middle'
            ).configure_axis(
                titleFont='Segoe UI', titleColor='#FFFFFF', labelColor='#CCCCCC'
            ).properties(width=1200, height=500).interactive()
            
            st.altair_chart(chart, use_container_width=False)
        else:
            st.info("No data available for the selected time range.")


# Page content
if selected_page == "Home":

    import streamlit as st
    import pandas as pd
    import re

    @st.cache_data(show_spinner="Fetching metadata...")
    def build_structured_prompt():
        base_prompt = """
    System: You are a Snowflake SQL assistant.
    Follow these rules:
    1. Only return valid SQL using the SNOWFLAKE database (schemas ACCOUNT_USAGE, ORGANIZATION_USAGE,READER_ACCOUNT_USAGE, or CORTEX).
    2. Do NOT use any column that is not listed under the table in the metadata below.
    3. Use accurate table and column names only.
    4. If the user asks for a SQL query, return **only** the raw SQL code — no explanations, comments, or extra text.
    5. You may join views if needed.
    6. Use below views and their columns for answer don not assume anything.
    7. Do NOT use columns like SCHEMA_NAME or DATABASE_NAME — use TABLE_SCHEMA and TABLE_CATALOG instead for SNOWFLAKE.ACCOUNT_USAGE.TABLES.
    8. Use 'NO' (not FALSE) for boolean-like VARCHAR fields like IS_TRANSIENT or DELETED for SNOWFLAKE.ACCOUNT_USAGE.TABLES .

    Available Views and Their Columns:

    SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_LOAD_HISTORY:
    - WAREHOUSE_NAME
    - AVG_RUNNING
    - AVG_QUEUED_LOAD
    - AVG_QUEUED_PROVISIONING
    - AVG_BLOCKED
    - START_TIME
    - END_TIME

    SNOWFLAKE.ACCOUNT_USAGE.AUTOMATIC_CLUSTERING_HISTORY:
    - DATABASE_NAME
    - SCHEMA_NAME
    - TABLE_NAME
    - CLUSTERING_KEY
    - NUM_BYTES_RECLUSTERED
    - NUM_BYTES_WRITTEN
    - END_TIME

    SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY:
    - RELEASE_VERSION
    - ROLE_NAME
    - ROLE_TYPE
    - ROWS_DELETED
    - ROWS_INSERTED
    - ROWS_PRODUCED
    - ROWS_UNLOADED
    - ROWS_UPDATED
    - ROWS_WRITTEN_TO_RESULT
    - SCHEMA_ID
    - SCHEMA_NAME
    - SECONDARY_ROLE_STATS
    - SESSION_ID
    - START_TIME
    - TOTAL_ELAPSED_TIME
    - TRANSACTION_BLOCKED_TIME
    - TRANSACTION_ID
    - USER_DATABASE_ID
    - USER_DATABASE_NAME
    - USER_NAME
    - USER_SCHEMA_ID
    - USER_SCHEMA_NAME
    - USER_TYPE
    - WAREHOUSE_ID
    - WAREHOUSE_NAME
    - WAREHOUSE_SIZE
    - WAREHOUSE_TYPE

    SNOWFLAKE.ACCOUNT_USAGE.TABLES:
    - TABLE_ID
    - TABLE_NAME
    - TABLE_SCHEMA_ID
    - TABLE_SCHEMA
    - TABLE_CATALOG_ID
    - TABLE_CATALOG
    - TABLE_OWNER
    - TABLE_TYPE
    - IS_TRANSIENT
    - IS_ICEBERG
    - IS_HYBRID
    - IS_DYNAMIC
    - IS_INSERTABLE_INTO
    - ROW_COUNT
    - RETENTION_TIME
    - SELF_REFERENCING_COLUMN_NAME
    - REFERENCE_GENERATION
    - USER_DEFINED_TYPE_CATALOG
    - USER_DEFINED_TYPE_NAME
    - USER_DEFINED_TYPE_SCHEMA
    - IS_TYPED
    - LAST_ALTERED
    - LAST_DDL
    - LAST_DDL_BY
    - DELETED
    - INSTANCE_ID
    - OWNER_ROLE_TYPE

    SNOWFLAKE.ACCOUNT_USAGE.USERS:
    - NAME
    - LOGIN_NAME
    - DISPLAY_NAME
    - CREATED_ON
    - DELETED_ON
    - DEFAULT_ROLE
    - DEFAULT_WAREHOUSE
    - DEFAULT_NAMESPACE
    - LAST_SUCCESS_LOGIN
    - OWNER
    - DISABLED

    SNOWFLAKE.ACCOUNT_USAGE.MATERIALIZED_VIEW_REFRESH_HISTORY:
    - START_TIME
    - END_TIME
    - CREDITS_USED
    - TABLE_ID
    - DATABASE_ID
    - SCHEMA_ID
    - TABLE_NAME
    - SCHEMA_NAME
    - DATABASE_NAME


    SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_LOAD_HISTORY:
    - WAREHOUSE_NAME
    - START_TIME
    - END_TIME
    - AVG_RUNNING
    - AVG_QUEUED_LOAD
    - AVG_QUEUED_PROVISIONING
    - AVG_BLOCKED


    SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_USERS:
    - CREATED_ON
    - ROLE
    - GRANTEE_NAME
    - GRANTED_BY

    SNOWFLAKE.ORGANIZATION_USAGE.USAGE_IN_CURRENCY_DAILY:
    - USAGE_DATE
    - USAGE_IN_CURRENCY
    - CURRENCY
    - CREDITS_USED

    """.strip()

        try:
            query = """
                SELECT TABLE_CATALOG, TABLE_SCHEMA, TABLE_NAME, COLUMN_NAME
                FROM SNOWFLAKE.INFORMATION_SCHEMA.COLUMNS
                WHERE TABLE_CATALOG = 'SNOWFLAKE'
                AND TABLE_SCHEMA IN ('ACCOUNT_USAGE', 'ORGANIZATION_USAGE', 'CORTEX')
                ORDER BY TABLE_SCHEMA, TABLE_NAME, ORDINAL_POSITION;

            """
            df = session.sql(query).to_pandas()
            df["FULL_NAME"] = "SNOWFLAKE." + df["TABLE_SCHEMA"] + "." + df["TABLE_NAME"]
            grouped = df.groupby("FULL_NAME")["COLUMN_NAME"].apply(list).to_dict()

            metadata_block = ""
            for view, columns in grouped.items():
                formatted = "\n- " + "\n- ".join(columns)
                metadata_block += f"\n\n{view}:\n{formatted}"

            return f"{base_prompt}\n{metadata_block.strip()}"

        except Exception as e:
            return f"Error generating prompt: {str(e)}"

    # -----------------------------
    # Generate AI Response
    # -----------------------------
    def generate_response(user_prompt):
        try:
            prompt = build_structured_prompt()

            # Clean up and escape the user's input
            safe_user_input = user_prompt.replace("$$", "").replace("'", "\\'").strip()
            full_prompt = f"{prompt}\n\nUser: {safe_user_input}".replace("'", "\\'")

            # Use a single-line SQL query (avoid indentation/multiline issues)
            cortex_sql = f"SELECT SNOWFLAKE.CORTEX.COMPLETE('mistral-large2', $$ {full_prompt} $$) AS response"

            result = session.sql(cortex_sql).collect()
            return result[0]["RESPONSE"].strip()
        except Exception as e:
            return f"Error: {str(e)}"

    # -----------------------------
    # Clean & extract SQL
    def extract_sql(text):
        # Remove any formatting, Markdown, or comments
        cleaned = re.sub(r"```(?:sql)?", "", text, flags=re.IGNORECASE).replace("```", "").replace("`", "").strip()
        cleaned = re.sub(r"--.*", "", cleaned)  # remove inline SQL comments
        match = re.search(r"(SELECT\s.+)", cleaned, re.IGNORECASE | re.DOTALL)
        return match.group(1).strip() if match else None

    # -----------------------------
    # Execute SQL Query
    # -----------------------------
    def run_query(query):
        try:
            df = session.sql(query).to_pandas()
            return None, df
        except Exception as e:
            return f"Query execution failed: {str(e)}", None

    @st.fragment
    def snowflake_query_assistant():
        st.markdown("""
        <style>
            /* Main container styling */
            .query-container {
                position: fixed;
                bottom: 0;
                right: 0;
                width: 100%;
                background: white;
                z-index: 1000;
                border-top: 1px solid #e0e0e0;
                padding: 10px;
                box-shadow: 0 -2px 10px rgba(0,0,0,0.1);
                display: flex;
                flex-direction: column;
            }

            /* Inner container */
            .query-inner {
                max-width: 400px;
                margin-left: auto;
                margin-right: 20px;
                padding: 10px;
            }

            /* App padding adjustment */
            .stApp {
                padding-bottom: 200px !important;
            }

            /* Compact styling */
            .query-container .stExpander {
                margin: 0 !important;
            }

            .query-container .stTextInput input {
                padding: 8px 12px !important;
            }

            .query-container .stButton button {
                padding: 8px 16px !important;
                margin-top: 8px !important;
            }

            /* History panel */
            .history-panel {
                background: #f9fafb;
                padding: 10px;
                border-radius: 8px;
                margin-bottom: 10px;
                max-height: 300px;
                overflow-y: auto;
            }

            /* Chat panel */
            .chat-panel {
                padding: 10px;
                border-radius: 8px;
                max-height: 400px;
                overflow-y: auto;
            }

            /* Message styling */
            .message {
                display: flex;
                margin-bottom: 12px;
                align-items: flex-start;
            }

            .user-message {
                justify-content: flex-end;
            }

            .assistant-message {
                justify-content: flex-start;
            }

            .message-content {
                max-width: 80%;
                padding: 10px 14px;
                border-radius: 8px;
                margin: 0 10px;
            }

            .user-message .message-content {
                background: #f0f2f6;
                border-bottom-right-radius: 0;
            }

            .assistant-message .message-content {
                background: #e6f7ff;
                border-bottom-left-radius: 0;
            }

            /* Avatar styling */
            .avatar {
                width: 32px;
                height: 32px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: bold;
            }

            .user-avatar {
                background: #4f46e5;
                color: white;
            }

            .assistant-avatar {
                background: #10b981;
                color: white;
            }

            /* Conversation items */
            .conversation-item {
                padding: 8px 12px;
                margin: 4px 0;
                border-radius: 4px;
                cursor: pointer;
                white-space: nowrap;
                overflow: hidden;
                text-overflow: ellipsis;
            }

            .conversation-item:hover {
                background: #f0f0f0;
            }

            .conversation-item.active {
                background: #e6f7ff;
                font-weight: 500;
            }

            /* SQL code blocks */
            .sql-code {
                background: #f8f8f8;
                padding: 8px;
                border-radius: 4px;
                font-family: monospace;
                margin-top: 8px;
            }

        </style>
        """, unsafe_allow_html=True)

        # Initialize session state
        if "chat_sessions" not in st.session_state:
            st.session_state.chat_sessions = []
            st.session_state.current_session = []
            st.session_state.active_session_idx = None

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        # Convert old entries to new format if needed
        for i in range(len(st.session_state.chat_history)):
            if isinstance(st.session_state.chat_history[i], str):
                st.session_state.chat_history[i] = {
                    "question": st.session_state.chat_history[i],
                    "sql": None,
                    "result": None
                }

        if "selected_chat_index" not in st.session_state:
            st.session_state.selected_chat_index = None

        if "current_conversation" not in st.session_state:
            st.session_state.current_conversation = []
        if "active_conversation_idx" not in st.session_state:
            st.session_state.active_conversation_idx = None
        if "processing" not in st.session_state:
            st.session_state.processing = False
        if "input_key" not in st.session_state:
            st.session_state.input_key = 0

        # Core function to handle input submission and response
        def handle_submit():
            user_input = st.session_state.chat_input.strip()

            if not user_input:
                return

            # Add user message
            user_msg = {
                "role": "user",
                "content": user_input,
                "sql": None,
                "result": None
            }

            if st.session_state.active_conversation_idx is not None:
                st.session_state.chat_history[st.session_state.active_conversation_idx]["messages"].append(user_msg)
            else:
                st.session_state.current_conversation.append(user_msg)

            # Generate assistant response
            response = generate_response(user_input)

            assistant_msg = {
                "role": "assistant",
                "content": response,
                "sql": None,
                "result": None
            }

            if not response.startswith("Error:") and "SELECT" in response.upper():
                sql = extract_sql(response)
                if sql:
                    error, data = run_query(sql)
                    assistant_msg["sql"] = sql
                    assistant_msg["result"] = data if not error else None
                    if error:
                        assistant_msg["content"] = f"{response}\n\nError: {error}"

            if st.session_state.active_conversation_idx is not None:
                st.session_state.chat_history[st.session_state.active_conversation_idx]["messages"].append(assistant_msg)
            else:
                st.session_state.current_conversation.append(assistant_msg)
                # Save to history only once, when it's a new conversation
                if len(st.session_state.current_conversation) == 1 and st.session_state.active_conversation_idx is None:
                    st.session_state.chat_history.append({
                        "messages": st.session_state.current_conversation.copy()
                    })
                    st.session_state.active_conversation_idx = len(st.session_state.chat_history) - 1

            # Clear input box
            st.session_state.chat_input = ""

        # Most Asked Questions
        most_asked_questions = {
            "Warehouse Usage": [
                "Show warehouse credit usage by day",
                "Which warehouses are most active this week?",
                "List warehouses with queued queries"
            ],
            "User Activity": [
                "Show users who haven't logged in recently",
                "List users with the most queries run",
                "Show user login activity"
            ],
            "Database Objects": [
                "List all tables in my database",
                "Show largest tables by storage",
                "Find materialized views needing refresh"
            ],
            "Performance": [
                "Find long-running queries",
                "Show queries with high compilation time",
                "List queries that spilled to disk"
            ],
            "Cost Management": [
                "Show daily credit consumption",
                "Find expensive queries",
                "Show storage costs by database"
            ]
        }

        # Main Container
        st.markdown('<div class="query-container"><div class="query-inner">', unsafe_allow_html=True)

        with st.expander("❄️ Snowflake Query Assistant", expanded=True):
            left_col, right_col = st.columns([1, 3])

            # Left Column - History Panel
            with left_col:
                st.subheader("Mostly Sunny AI")

                if st.button("➕ New Chat", key="new_chat"):
                    if st.session_state.current_conversation:
                        st.session_state.chat_history.append({
                            "messages": st.session_state.current_conversation.copy()
                        })
                    st.session_state.current_conversation = []
                    st.session_state.active_conversation_idx = None
                    st.session_state.input_key += 1

                # Most Asked Questions
                with st.container():
                    st.markdown("** Common Queries**")
                    # Flatten the questions into a single list with categories
                    all_questions = []
                    for category, questions in most_asked_questions.items():
                        all_questions.extend([f"{category}: {q}" for q in questions])
                    
                    # Create selectbox widget
                    selected_question = st.selectbox(
                        "Select a common question:",
                        options=[""] + all_questions,
                        format_func=lambda x: x.split(": ", 1)[1] if x else "Select a question...",
                        key=f"common_queries_select_{st.session_state.input_key}",
                        help="Select a common question to add to chat"
                    )
                    
                    # Modified Add to Chat button
                    if st.button("Add to Chat", key=f"add_question_{st.session_state.input_key}"):
                        if selected_question and selected_question != "":
                            question_text = selected_question.split(": ", 1)[1]
                            st.session_state.chat_input = question_text
                            # Directly call handle_submit without rerun
                            handle_submit()
                            # Instead of rerun, we increment the input key to refresh the fragment
                            st.session_state.input_key += 1
                
                with st.container():
                    st.markdown('<div class="history-panel">', unsafe_allow_html=True)
                    if st.session_state.chat_history:
                        for idx, conv in enumerate(st.session_state.chat_history):
                            first_msg = conv["messages"][0]["content"] if conv["messages"] else "Empty conversation"
                            if st.button(
                                f"💬 {first_msg[:30]}{'...' if len(first_msg) > 30 else ''}",
                                key=f"hist_{idx}",
                                help=first_msg
                            ):
                                st.session_state.active_conversation_idx = idx
                                st.session_state.current_conversation = []
                                st.session_state.input_key += 1
                                
                    else:
                        st.info("No past conversations")
                    st.markdown('</div>', unsafe_allow_html=True)

            # Right Column - Chat Panel
            with right_col:
                # Determine which messages to show
                messages_to_show = []
                if st.session_state.active_conversation_idx is not None:
                    messages_to_show = st.session_state.chat_history[st.session_state.active_conversation_idx]["messages"]
                else:
                    messages_to_show = st.session_state.current_conversation
                
                with st.container():
                    st.markdown('<div class="chat-panel">', unsafe_allow_html=True)
                    
                    # Display messages
                    for msg in messages_to_show:
                        if msg["role"] == "user":
                            st.markdown(f"""
                            <div class="message user-message">
                                <div class="message-content">
                                    <strong>You:</strong> {msg['content']}
                                </div>
                                <div class="avatar user-avatar">U</div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                            <div class="message assistant-message">
                                <div class="avatar assistant-avatar">A</div>
                                <div class="message-content">
                                    <strong>Assistant:</strong> {msg['content']}
                                    {f'<div class="sql-code">{msg["sql"]}</div>' if msg.get("sql") else ''}
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            if msg.get("result") is not None:
                                if not msg["result"].empty:
                                    st.markdown("**Result Preview:**")
                                    st.dataframe(msg["result"])
                                else:
                                    st.warning("No results found")
                    st.markdown('</div>', unsafe_allow_html=True)

                # Input state management
                if "chat_input" not in st.session_state:
                    st.session_state.chat_input = ""

                # Display the input box with on_change handler
                st.text_input(
                    "Ask your question:",
                    placeholder="Show total credit usage in currency",
                    key="chat_input",
                    on_change=handle_submit
                )

        # Call the fragment in your main app
    snowflake_query_assistant()

    st.markdown("<br>",unsafe_allow_html=True)

    with stylable_container(
    key="tab-card",
    css_styles="""
        {
        background: #41CFFA;
        border-radius: 5px;
        width: 1000px;
        margin: 2rem auto;
        box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                    0 6px 18px rgba(0,0,0,0.25);
        border: 1px solid rgba(255,255,255,0.1);
        overflow: hidden;
        position: relative;
        transition: all 0.3s ease;
        }
                /* Card Hover Effects */
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s, box-shadow 0.3s;
        margin-bottom: 20px;
    }

    .card:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 12px rgba(0, 0, 0, 0.2);
    }
    """
    ):
        if "selected_tab" not in st.session_state:
            st.session_state.selected_tab = "Overview"

        selected = option_menu(
            menu_title=None,
            options=[
                "Overview", "Warehouse", "Autoclustering", 
                "Query", "Stage Analysis", "Snowpipe",
                "Storage", "Task", "Custom Alerts"
            ],
            icons=[
                "bar-chart-line", "server", "diagram-3",
                "terminal", "layers", "cloud-arrow-up",
                "hdd-network", "clock", "bell-fill"
            ],
            orientation="horizontal",
            styles={
                "container": {
                    "background": "transparent !important",
                    "backdrop-filter": "blur(10px)",
                    "border-radius": "16px",
                    "box-shadow": "none !important",
                },
                "nav-link": {
                    "font-size": "13px",
                    "font-weight": "500",
                    "color": "#b2beb5",
                    "border-radius": "12px",
                    "background-color": "transparent !important",
                    "transition": "all 0.3s ease !important",
                },
                "nav-link:hover": {
                    "background-color": "rgba(224, 245, 255, 0.15) !important",
                    "color": "#00B4F0 !important",
                    "transform": "translateY(-3px) !important",
                    "box-shadow": "0 8px 20px rgba(0,0,0,0.1) !important"
                },
                "nav-link-selected": {
                    "background-color": "rgba(224, 245, 255, 0.3) !important",
                    "color": "#00B4F0 !important",
                    "font-weight": "600 !important",
                    "transform": "translateY(-3px) !important",
                    "box-shadow": "0 8px 24px rgba(0,0,0,0.2) !important"
                },
                "icon": {
                    "color": "#00B4F0 !important",
                    "font-size": "16px !important",
                },
            }
        )
        if selected != st.session_state.selected_tab:
            st.session_state.selected_tab = selected

    if st.session_state.selected_tab == "Overview":

        @st.cache_data(ttl=600)
        def fetch_kpis():
            # Storage Used (Always current)
            storage_df = session.sql("""
                SELECT ROUND(SUM(STORAGE_BYTES)/1024, 2) AS STORAGE_USED_GB
                FROM SNOWFLAKE.ACCOUNT_USAGE.STORAGE_USAGE
            """).to_pandas()
            storage_used = storage_df['STORAGE_USED_GB'].iloc[0]
            monthly_cost = round(float(storage_used) * 0.03, 2)

            # Average Query Time: This week vs last week
            query_df = session.sql("""
                SELECT
                    CASE
                        WHEN START_TIME > DATEADD(day, -7, CURRENT_TIMESTAMP) THEN 'CURRENT'
                        WHEN START_TIME BETWEEN DATEADD(day, -14, CURRENT_TIMESTAMP) AND DATEADD(day, -7, CURRENT_TIMESTAMP) THEN 'PREVIOUS'
                    END AS PERIOD,
                    ROUND(AVG(TOTAL_ELAPSED_TIME)/1000, 2) AS AVG_TIME
                FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                WHERE START_TIME > DATEADD(day, -14, CURRENT_TIMESTAMP)
                GROUP BY PERIOD
            """).to_pandas()
            current_time = query_df.loc[query_df['PERIOD'] == 'CURRENT', 'AVG_TIME'].values[0]
            previous_time = query_df.loc[query_df['PERIOD'] == 'PREVIOUS', 'AVG_TIME'].values[0]
            delta_time = round(current_time - previous_time, 2)

            # Failed Queries: This week vs last week
            failed_df = session.sql("""
                SELECT
                    CASE
                        WHEN START_TIME > DATEADD(day, -7, CURRENT_TIMESTAMP) THEN 'CURRENT'
                        WHEN START_TIME BETWEEN DATEADD(day, -14, CURRENT_TIMESTAMP) AND DATEADD(day, -7, CURRENT_TIMESTAMP) THEN 'PREVIOUS'
                    END AS PERIOD,
                    COUNT(*) AS FAILED_COUNT
                FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                WHERE ERROR_CODE IS NOT NULL
                AND START_TIME > DATEADD(day, -14, CURRENT_TIMESTAMP)
                GROUP BY PERIOD
            """).to_pandas()
            current_failed = failed_df.loc[failed_df['PERIOD'] == 'CURRENT', 'FAILED_COUNT'].values[0]
            previous_failed = failed_df.loc[failed_df['PERIOD'] == 'PREVIOUS', 'FAILED_COUNT'].values[0]
            delta_failed = current_failed - previous_failed

            return storage_used, monthly_cost, current_time, delta_time, current_failed, delta_failed

        # -----------------------------
        # Fetch Data
        # -----------------------------
        storage, cost, avg_time, delta_time, failed, delta_failed = fetch_kpis()

        # -----------------------------
        # UI Layout
        # -----------------------------
        # st.set_page_config(page_title="Snowflake Cost Optimizer", layout="wide")
        st.markdown("<br>", unsafe_allow_html=True)  # adds one line space
        st.markdown("<br>", unsafe_allow_html=True)  # adds one line space

        st.markdown("""
        <style>
        .soft-blue-strip {
            background: linear-gradient(90deg, #e6f0ff, #b3d4ff, #8cc2ff);
            padding: 40px 25px;
            position: relative;
            overflow: hidden;
            border-radius: 12px;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.3);
        }

        .cloud-marquee {
            color: #001f3f;
            font-size: 26px;
            font-weight: 600;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            white-space: nowrap;
            animation: floatText 11s linear infinite;
            opacity: 0.9;
        }

        @keyframes floatText {
            0% { transform: translateX(100%); }
            100% { transform: translateX(-100%); }
        }

        .bubble {
            position: absolute;
            background: rgba(140, 194, 255, 0.3);
            border-radius: 50%;
            animation: bubbleUp 11s infinite;
        }

        @keyframes bubbleUp {
            0% { transform: translateY(0) scale(0.3); opacity: 0; }
            30% { opacity: 0.4; }
            100% { transform: translateY(-500px) scale(1.5); opacity: 0; }
        }

        .wave-border {
            position: absolute;
            height: 20px;
            width: 100%;
            bottom: -1px;
            left: 0;
            background: url("data:image/svg+xml,%3Csvg viewBox='0 0 1440 120' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1440 21.21V120H0V21.21C120 35.07 240 42 360 42s240-6.93 360-20.79c88.328-8.793 154.28-12.742 216-12.742 56.66 0 107.72 3.686 156.5 9.349 59.19 6.831 113.1 16.651 167 16.651z' fill='%23ffffff' fill-opacity='0.3'/%3E%3C/svg%3E");
        }
        </style>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="soft-blue-strip">
            <div class="wave-border"></div>
            <div class="cloud-marquee">
                 Snowflake Cost Optimizer
            </div>
            <div class="bubble" style="width: 40px; height: 40px; left: 15%;"></div>
            <div class="bubble" style="width: 30px; height: 30px; left: 35%;"></div>
            <div class="bubble" style="width: 25px; height: 25px; left: 70%;"></div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)  # adds one line space
        st.markdown("<br>", unsafe_allow_html=True)  # adds one line space

        # --- Styles ---
        st.markdown("""
            <style>
            .kpi-card {
                padding: 20px;
                border-radius: 10px;
                color: white;
                height: 165px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.15);
                display: flex;
                flex-direction: column;
                justify-content: space-between;
            }
            .title { font-size: 19px; font-weight: 500; }
            .value { font-size: 35px; font-weight: 700; margin-top: 10px; }
            .delta { font-size: 16px; font-weight: 500; }
            </style>
        """, unsafe_allow_html=True)

        def render_kpi(color, title, current, previous, unit="", is_currency=False, reverse=False):
            """
            Renders a KPI card with visual delta and previous value context.
            
            :param color: Background color
            :param title: Title of the KPI
            :param current: Current value (numeric)
            :param previous: Previous value to compare (numeric)
            :param unit: Optional unit like 'GB', 'sec', '%'
            :param is_currency: If True, formats as $
            :param reverse: If True, lower is better (e.g., query time)
            """
            # Calculate delta
            delta_value = round(current - previous, 2)
            arrow = "▲" if delta_value >= 0 else "▼"

            # Flip context if reverse
            performance_better = delta_value < 0 if reverse else delta_value > 0
            delta_color = "#00e676" if performance_better else "#ff5252"
            context_label = "Improved" if performance_better else "Worsened"

            # Format values
            formatted_current = f"${current:.2f}" if is_currency else f"{current:.2f}"
            formatted_prev = f"${previous:.2f}" if is_currency else f"{previous:.2f}"
            delta_str = f"{arrow} {abs(delta_value):.2f} ({context_label})"

            # Optional unit
            if unit:
                formatted_current += f" {unit}"
                formatted_prev += f" {unit}"

            return f"""
            <div class="kpi-card" style="background-color: {color};">
                <div class="title">{title}</div>
                <div class="value">{formatted_current}</div>
                <div class="delta" style="color: {delta_color}; font-weight:600; font-size: 16px;">{delta_str}</div>
                <div class="prev" style="font-size:0.8rem; color:white; margin-top:0.2rem;">
                    Previous: {formatted_prev}
                </div>
            </div>
            """


        # -----------------------------
        # KPI Cards
        # -----------------------------
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(render_kpi("#2EAFFF", "Storage Used (GB)", storage, 0), unsafe_allow_html=True)
            st.markdown("<br>",unsafe_allow_html=True)
            st.markdown(render_kpi("#2EAFFF", "Failed Queries (7 days)", failed, delta_failed), unsafe_allow_html=True)

        with col2:
            st.markdown(render_kpi("#2EAFFF", "Monthly Cost", cost, 0, is_currency=True), unsafe_allow_html=True)
        with col3:
            st.markdown(render_kpi("#2EAFFF", "Avg Query Time (s)", avg_time, delta_time, reverse=True), unsafe_allow_html=True)
        

        st.markdown("---")
                # Get base64 string of the icon
        icon_base64 = image_to_base64("images/tasks.png")

        # Set custom layout using HTML + CSS
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                display: flex;
                justify-content: space-between;
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 18px 0;
                align-items: center;
            }}

            .workflow-text {{
                max-width: 30%;
                padding-right: 40px;
            }}

            .snowflake-title {{
                font-size: 60px;
                font-weight: 900;
                line-height: 1.1;
                margin: 0 0 0px 0;
                background: linear-gradient(60deg, #00bfff 20%, #0066ff 80%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                
            }}

            .heading-description {{
                font-size: 18px;
                color: #2e2e38;
                line-height: 1.6;
                margin-bottom: 15px;
                max-width: 95%;
                opacity: 0.95;
                text-align: justify;
            }}

            .workflow-features {{
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 18px;
                width: 60%;
            }}

            .feature-block {{
                background: white;
                padding: 20px;
                border-radius: 14px;
                box-shadow: 0 4px 16px rgba(0,110,255,0.08);
                transition: transform 0.2s ease, box-shadow 0.2s ease;
                cursor: pointer;
            }}

            .feature-block:hover {{
                transform: translateY(-5px);
                box-shadow: 0 6px 20px rgba(0,110,255,0.15);
            }}

            .feature-block img {{
                width: 48px;
                height: 48px;
                margin-bottom: 12px;
            }}

            .feature-block h4 {{
                font-size: 16px;
                font-weight: 700;
                color: #2e2e38;
                margin: 0 0 3px 0;
            }}

            .feature-block p {{
                font-size: 14px;
                color: #333;
                line-height: 1.5;
                margin: 0;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Snowflake-Credit usage
                    </h1>
                    <p class="heading-description">
                        A powerful visualization of credits consumed by your Snowflake account over time. You can customize the view by selecting the graph's time period.</p>
                </div>
                <div class="workflow-features">
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                        <h4>Time-Based Filtering</h4>
                        <p>Switch between different time frames to explore daily, weekly, or monthly credit usage trends.</p>
                    </div>
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Views Icon">
                        <h4>Usage Visualization</h4>
                        <p>Visualize how Snowflake credits are consumed over time, helping you spot peaks and dips easily.</p>
                    </div>
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Automation Icon">
                        <h4>Interactive Graphs</h4>
                        <p>Use interactive and responsive charts to better understand usage patterns and optimize resources.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        show_credit_usage_chart(session)



#----------------------------------------------------------------
        # Get base64 string of the icon
        icon_base64 = image_to_base64("images/tasks.png")

        # Set custom layout using HTML + CSS
        st.markdown(
        f"""
        <style>
        .workflow-container {{
            display: flex;
            justify-content: space-between;
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
            align-items: center;
        }}

        .workflow-text {{
            max-width: 40%;
            padding-right: 40px;
        }}

        .snowflake-title {{
            font-size: 60px;
            font-weight: 850;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: justify;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
            text-align: justify;
        }}

        .workflow-features {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
            width: 60%;
        }}

        .feature-block {{
            background: white;
            padding: 16px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,110,255,0.06);
            min-height: 180px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            cursor: pointer;
        }}

        .feature-block:hover {{
        transform: translateY(-5px);
        box-shadow: 0 6px 20px rgba(0,110,255,0.15);
        }} 

        .feature-block img {{
            width: 48px;
            height: 48px;
            margin-bottom: 2px;
        }}

        .feature-block h4 {{
            font-size: 16px;
            font-weight: 700;
            color: #2e2e38;
            margin: 0 0 4px 0;
        }}

        .feature-block p {{
            font-size: 14px;
            color: #333;  /* Dark grey tone for clarity */
            line-height: 1.4;
            margin: 0;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Service Usage Trend
                </h1>
                <p class="heading-description">
                    Usage in dollars by different services in Cost Optimizer. Visualize which Snowflake services are driving the most cost.
                </p>
            </div>
            <div class="workflow-features">
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                    <h4>Warehouse Usage</h4>
                    <p>Analyze dollar spend across virtual warehouses over time.</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Views Icon">
                    <h4>Cloud Services</h4>
                    <p>View the cost breakdown from services like metadata and storage access.</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Automation Icon">
                    <h4>Daily Trends</h4>
                    <p>Monitor daily usage patterns and forecast future service costs.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
        )
        service_data = fetch_service_data()

        if not service_data.empty:
            # Create enhanced Altair chart
            base = alt.Chart(service_data).encode(
                x=alt.X("USAGE_TYPE:N", title="Service Type", axis=alt.Axis(labelAngle=-45, grid=False)),
                y=alt.Y("USAGE_IN_CURRENCY:Q", title="Usage ($)", axis=alt.Axis(gridColor='#434343'),scale=alt.Scale(domain=[0, 1000],clamp=True)),
                tooltip=[
                    alt.Tooltip("USAGE_TYPE", title="Service Type"),
                    alt.Tooltip("USAGE_IN_CURRENCY", title="Usage", format="$.2f")
                ]
            ).properties(
                height=500,
                title="Service Usage Breakdown"
            )

            # Create bar chart with gradient and effects
            bars = base.mark_bar(
                # cornerRadiusTop=5,
                stroke='#4B9CD3',
                strokeWidth=1
            ).encode(
                color=alt.Color(
                    "USAGE_TYPE:N",
                    legend=None,
                    scale=alt.Scale(range=['#F48FB1', '#C2185B', '#FF80AB', '#F06292']),
                )
            ).properties(
                width=1200
            )

            # Add text labels
            text = base.mark_text(
                align='center',
                baseline='bottom',
                dy=-5,
                color='white',
                fontSize=12 
            ).encode(
                text=alt.Text("USAGE_IN_CURRENCY:Q", format="$.2f")
            )

            with stylable_container(
                    key="chart-card-2",
                    css_styles="""
                        {
                        background: #1A1D24;                     /* Match chart background color */
                        padding: 2rem;                           /* Adjusted padding for chart */
                        border-radius: 20px;                     /* Match chart corner radius */
                        width: 1300px;                            /* Slightly wider than chart width */
                        margin: 2rem auto;                       /* Centered with vertical spacing */
                        box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                                    0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                        border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                        overflow: hidden;                        /* Ensure chart stays within card */
                        position: relative;                     /* For potential overlay effects */
                        transition: all 0.3s ease;              /* Smooth transition for hover effect */
                        }
                        /* Hover effect */
                        .chart-card:hover {
                            transform: translateY(-5px);
                            box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                        0 12px 24px rgba(0,0,0,0.3);
                            transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                        }
                    """
            ):
                # Combine elements and configure
                chart = (bars + text).configure(
                    background='transparent'
                ).configure_view(
                    strokeWidth=0
                ).configure_title(
                    fontSize=20,
                    color='#FFFFFF',
                    anchor='middle'
                ).configure_axis(
                    titleColor='#FFFFFF',
                    labelColor='#FFFFFF',
                    domainColor='#FFFFFF'
                )

                st.altair_chart(chart, use_container_width=False)
        else:
            st.info("No service usage data available.")
#------------------------------------------- Top queries

        # Get base64 string of the icon
        icon_base64 = image_to_base64("images/tasks.png")

        # Set custom layout using HTML + CSS
        st.markdown(
        f"""
        <style>
        .workflow-container {{
            display: flex;
            justify-content: space-between;
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
            align-items: center;
        }}

        .workflow-text {{
            max-width: 40%;
            padding-right: 40px;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}

        .workflow-features {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
            width: 60%;
        }}

        .feature-block {{
            background: white;
            padding: 16px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,110,255,0.06);
            min-height: 180px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            cursor: pointer;
        }}

        .feature-block:hover {{
        transform: translateY(-5px);
        box-shadow: 0 6px 20px rgba(0,110,255,0.15);
        }}  

        .feature-block img {{
            width: 48px;
            height: 48px;
            margin-bottom: 2px;
        }}

        .feature-block h4 {{
            font-size: 16px;
            font-weight: 700;
            color: #2e2e38;
            margin: 0 0 4px 0;
        }}

        .feature-block p {{
            font-size: 14px;
            color: #666;
            line-height: 1.4;
            margin: 0;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Top Costly Queries
                </h1>
                <p class="heading-description">
                    Identify and optimize resource-intensive queries impacting your Snowflake environment.
                </p>
            </div>
            <div class="workflow-features">
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                    <h4>Credit Consumption</h4>
                    <p>Pinpoint high credit usage queries across warehouses</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Views Icon">
                    <h4>Performance Insights</h4>
                    <p>Execution metrics with optimization recommendations</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Automation Icon">
                    <h4>Trend Analysis</h4>
                    <p>Monitor cost patterns and historical spending trends</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

        @st.cache_data(ttl=3600)  
        def run_snowflake_query(query):
            return session.sql(query).to_pandas()

        query = """
        SELECT 
            QUERY_ID,
            USER_NAME,
            WAREHOUSE_NAME,
            DATABASE_NAME,
            SCHEMA_NAME,
            QUERY_TEXT,
            START_TIME,
            END_TIME,
            TOTAL_ELAPSED_TIME / 1000 AS EXECUTION_TIME_SEC,
            BYTES_SCANNED / POWER(1024, 3) AS BYTES_SCANNED_GB,
            CREDITS_USED_CLOUD_SERVICES AS CREDITS_USED
        FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
        WHERE START_TIME >= DATEADD(DAY, -30, CURRENT_TIMESTAMP)
            AND DATABASE_NAME NOT IN ('APP_DATABASE', 'COMPUTE_USAGE')
            AND CREDITS_USED_CLOUD_SERVICES IS NOT NULL
        ORDER BY CREDITS_USED_CLOUD_SERVICES DESC
        LIMIT 25;
        """

        df = run_snowflake_query(query)
        st.dataframe(df)  
#-------------------------------------------------------------------------------------------------------------------

        import streamlit as st
        import pandas as pd

        # Function to fetch databases and schemas
        def fetch_databases_and_schemas():
            databases_query = "SHOW DATABASES"
            databases_data = session.sql(databases_query).collect()
            database_names = [row[1] for row in databases_data]

            schemas_by_database = {}
            for db in database_names:
                schemas_query = f"SHOW SCHEMAS IN DATABASE {db}"
                schemas_data = session.sql(schemas_query).collect()
                schemas_by_database[db] = [row[1] for row in schemas_data]

            return database_names, schemas_by_database

        # Fetch databases and schemas
        database_names, schemas_by_database = fetch_databases_and_schemas()

        # Header
        icon_base64 = image_to_base64("images/tasks.png")

        st.markdown(
        f"""
        <style>
        .workflow-container {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            padding: 40px;
            background-color: #fef4ff; /* Light pastel background */
            font-family: Arial, sans-serif;
        }}

        .workflow-text {{
            max-width: 40%;
        }}

        .snowflake-title {{
            font-size: 60px;
            font-weight: 1200;
            line-height: 1.2;
            margin-bottom: 12px;
            font-family: 'Segoe UI', sans-serif;
        }}

        .snowflake-title .blue {{
            color: #00bfff;  /* Snowflake blue */
        }}

        .snowflake-title .dark {{
            color: #2e2e38;  /* Deep charcoal */
        }}

        .workflow-text p {{
            font-size: 18px;
            color: #444;
        }}

        .workflow-features {{
            display: flex;
            gap: 60px;
        }}

        .feature-block {{
            text-align: left;
            max-width: 180px;
        }}

        .feature-block img {{
            width: 48px;
            height: 48px;
            margin-bottom: 16px;
        }}

        .feature-block h4 {{
            font-size: 16px;
            font-weight: bold;
            margin-bottom: 6px;
        }}

        .feature-block p {{
            font-size: 14px;
            color: #555;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    <span class="blue">Custom SQL</span><br>
                    <span class="dark">Query.</span>
                </h1>
                <p>Run your own SQL queries directly by choosing a database and schema. Useful templates included!</p>
            </div>
            <div class="workflow-features">
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                    <h4>Query Interface</h4>
                    <p>Select from databases and schemas to run your own SQL queries effortlessly.</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Views Icon">
                    <h4>Prebuilt Templates</h4>
                    <p>Utilize curated SQL templates for common operations like cost breakdown and usage stats.</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Automation Icon">
                    <h4>Instant Results</h4>
                    <p>Execute queries instantly and view results in an interactive format for faster decisions.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
        )

        @st.fragment
        def query_editor_fragment():
            with stylable_container(
                key="Custom-query-editor",
                css_styles="""
                {
                    background: #00bfff;                     /* Match chart background color */
                    padding: 2rem;                           /* Adjusted padding for chart */
                    border-radius: 20px;                     /* Match chart corner radius */
                    width: 1300px;                           /* Slightly wider than chart width */
                    margin: 2rem auto;                       /* Centered with vertical spacing */
                    box-shadow: 0 16px 32px rgba(0,0,0,0.3),
                    0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                    border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                    overflow: hidden;                        /* Ensure chart stays within card */
                    position: relative;                     /* For potential overlay effects */
                    transition: all 0.3s ease;              /* Smooth transition for hover effect */
                }
                /* Hover effect */
                .chart-card:hover {
                    transform: translateY(-5px);
                    box-shadow: 0 24px 48px rgba(0,0,0,0.4),
                    0 12px 24px rgba(0,0,0,0.3);
                    transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */
                }
                """
            ):
                # Database and Schema selectors
                col1, col2 = st.columns(2)

                st.markdown("""
                    <style>
                    /* Style the selectbox input area */
                    .stSelectbox > div[data-baseweb="select"] {
                        background-color: #000000 !important;  /* black background */
                        color: #ffffff !important;             /* white text */
                        border-radius: 8px;
                    }

                    /* Style the text inside the dropdown */
                    .stSelectbox span {
                        color: #ffffff !important;
                    }

                    /* Style the dropdown options */
                    div[role="listbox"] {
                        background-color: #000000 !important;
                        color: #ffffff !important;
                    }

                    /* Ensure label remains white */
                    label, .stSelectbox label {
                        color: #ffffff !important;
                        font-weight: bold;
                    }
                    </style>
                """, unsafe_allow_html=True)

                with col1:
                    selected_database = st.selectbox("Select Database:", database_names)

                with col2:
                    available_schemas = schemas_by_database[selected_database]
                    selected_schema = st.selectbox("Select Schema:", available_schemas)

                # Function to fetch table and column keywords
                def get_autocomplete_keywords(database, schema):
                    try:
                        tables_query = f"SHOW TABLES IN {database}.{schema}"
                        tables_data = session.sql(tables_query).collect()
                        table_names = [row[1] for row in tables_data]
                    except:
                        table_names = []

                    column_keywords = []
                    for table in table_names:
                        try:
                            desc_query = f"DESC TABLE {database}.{schema}.{table}"
                            cols = session.sql(desc_query).collect()
                            col_names = [col[0] for col in cols]
                            column_keywords.extend(col_names)
                        except:
                            pass

                    base_keywords = ["SELECT", "FROM", "WHERE", "GROUP BY", "ORDER BY", "LIMIT", "JOIN", "LEFT JOIN", "RIGHT JOIN"]
                    return list(set(base_keywords + table_names + column_keywords))

                # Generate SQL suggestions
                autocomplete_keywords = get_autocomplete_keywords(selected_database, selected_schema)

                sql_templates = {
                    "": "",

                    #  Exploration Queries
                    " List all tables": f"SHOW TABLES IN {selected_database}.{selected_schema};",
                    " Select all from a table": f"SELECT * FROM {selected_schema}.your_table_name;",
                    " Count rows in a table": f"SELECT COUNT(*) FROM {selected_schema}.your_table_name;",
                    " Top 10 records": f"SELECT * FROM {selected_schema}.your_table_name LIMIT 10;",
                    " Describe a table": f"DESC TABLE {selected_database}.{selected_schema}.your_table_name;",
                    " Get table columns": f"SHOW COLUMNS IN TABLE {selected_database}.{selected_schema}.your_table_name;",
                    " Records by specific month": (
                       f"SELECT * FROM {selected_schema}.your_table_name\n"
                        f"WHERE TO_CHAR(date_column, 'YYYY-MM') = '2024-04';"
                    ),

                    # 🛠️ Snowflake-Specific Admin Queries
                    " Show warehouses": "SHOW WAREHOUSES;",
                    " Show pipes": f"SHOW PIPES IN SCHEMA {selected_database}.{selected_schema};",
                    " Show tasks": f"SHOW TASKS IN SCHEMA {selected_database}.{selected_schema};",
                    " Task execution history": "SELECT * FROM TABLE(INFORMATION_SCHEMA.TASK_HISTORY()) LIMIT 100;",
                    " Warehouse usage metrics": (
                        "SELECT * FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY "
                        "ORDER BY START_TIME DESC LIMIT 100;"
                    ),

                    # JOIN Examples
                    " INNER JOIN": (
                        f"SELECT a.*, b.* FROM {selected_schema}.table_a a\n"
                        f"INNER JOIN {selected_schema}.table_b b ON a.id = b.id;"
                    ),
                    " LEFT JOIN": (
                        f"SELECT a.*, b.* FROM {selected_schema}.table_a a\n"
                        f"LEFT JOIN {selected_schema}.table_b b ON a.id = b.id;"
                    ),
                    " RIGHT JOIN": (
                        f"SELECT a.*, b.* FROM {selected_schema}.table_a a\n"
                        f"RIGHT JOIN {selected_schema}.table_b b ON a.id = b.id;"
                    ),
                    " FULL OUTER JOIN": (
                        f"SELECT a.*, b.* FROM {selected_schema}.table_a a\n"
                        f"FULL OUTER JOIN {selected_schema}.table_b b ON a.id = b.id;"
                    ),

                    # Analytic Functions
                    " RANK by column": (
                        f"SELECT *, RANK() OVER (ORDER BY numeric_column DESC) AS rank\n"
                        f"FROM {selected_schema}.your_table_name;"
                    ),
                    " LAG example": (
                        f"SELECT *,\n"
                        f"LAG(numeric_column) OVER (PARTITION BY category_column ORDER BY date_column) AS prev_value\n"
                        f"FROM {selected_schema}.your_table_name;"
                    ),
                    " LEAD example": (
                        f"SELECT *,\n"
                        f"LEAD(numeric_column) OVER (PARTITION BY category_column ORDER BY date_column) AS next_value\n"
                        f"FROM {selected_schema}.your_table_name;"
                    ),

                    # Partitioned Aggregation
                    " COUNT by partition": (
                        f"SELECT *,\n"
                        f"COUNT(*) OVER (PARTITION BY category_column) AS category_count\n"
                        f"FROM {selected_schema}.your_table_name;"
                    ),
                    " SUM by partition": (
                        f"SELECT *,\n"
                        f"SUM(amount_column) OVER (PARTITION BY user_id ORDER BY transaction_date) AS running_total\n"
                        f"FROM {selected_schema}.your_table_name;"
                    ),

                    # Write / Modify Queries
                    " Delete rows (use with caution!)": (
                        f"DELETE FROM {selected_schema}.your_table_name WHERE condition_here;"
                    ),
                    " Insert sample data": (
                        f"INSERT INTO {selected_schema}.your_table_name (column1, column2)\n"
                        f"VALUES ('value1', 'value2');"
                    ),
                    " Update a record": (
                        f"UPDATE {selected_schema}.your_table_name\n"
                        f"SET column_name = 'new_value'\n"
                        f"WHERE condition_here;"
                    ),
                    " Create a new table": (
                        f"CREATE OR REPLACE TABLE {selected_schema}.new_table_name (\n"
                        f"    id INT,\n"
                        f"    name STRING,\n"
                        f"    created_at TIMESTAMP\n"
                        f");"
                    ),
                    " Copy data from another table": (
                        f"CREATE TABLE {selected_schema}.new_table AS\n"
                        f"SELECT * FROM {selected_schema}.existing_table;"
                    )
                }

                template_choice = st.selectbox("💡 SQL Templates (Optional)", options=list(sql_templates.keys()))
                default_code = sql_templates.get(template_choice, "")

                # Style for editor
                st.markdown(
                    """
                    <style>
                    .ace_editor, .ace_content, .ace_scroller {
                        border: 2px solid #00B4F0 !important;
                        border-radius: 10px !important;
                        background-color: #1a1d24 !important;  /* dark background */
                        color: white !important;
                        font-size: 16px !important;
                        font-family: 'Fira Code', monospace !important;
                    }

                    .ace_gutter {
                        background-color: #2a2e38 !important;
                        color: #ccc !important;
                        border-radius: 10px 0 0 10px;
                    }

                    .ace_marker-layer .ace_active-line {
                        background: rgba(0,180,240,0.1) !important;
                    }

                    .ace_print-margin {
                        display: none;
                    }
                    </style>
                    """,
                    unsafe_allow_html=True
                )

                # VS Code-style ACE editor with Snowflake light theme
                custom_query = st_ace(
                    value=default_code,
                    placeholder="Enter your SQL query here...",
                    language="sql",
                    theme="chrome",  
                    keybinding="vscode",
                    font_size=16,
                    tab_size=4,
                    show_gutter=True,
                    show_print_margin=False,
                    wrap=True,
                    auto_update=False, 
                    readonly=False,
                    min_lines=10,
                    max_lines=30
                )   

                # Execute the custom query
                if st.button("Execute Query"):
                    if custom_query:
                        try:
                            query_result = session.sql(custom_query).collect()
                            if query_result:
                                result_df = pd.DataFrame(query_result)
                                st.write("Query Results:")
                                st.dataframe(result_df, use_container_width=False)
                                                                                                            
                                # CSV Download
                                csv = result_df.to_csv(index=False)
                                st.download_button("Download CSV", csv, "query_results.csv", "text/csv")
                            else:
                                st.write("Query returned no results.")
                        except Exception as e:
                            st.error(f"Error executing query: {e}")
                    else:
                        st.warning("Please enter a SQL query.")
                        
                st.markdown("""
                    <style>
                    /* Expander Background (unchanged) */
                    div[data-testid="stExpander"] {
                        background: linear-gradient(135deg, #6ec1ff, #a7dbff);
                        border: 1px solid #99d5ff;
                        border-radius: 16px;
                        box-shadow: 0 8px 18px rgba(0, 105, 180, 0.25), inset 0 1px 1px rgba(255, 255, 255, 0.15);
                        transition: all 0.3s ease-in-out;
                        margin-top: 12px;
                    }

                    div[data-testid="stExpander"]:hover {
                        transform: translateY(-3px);
                        box-shadow: 0 12px 24px rgba(0, 105, 180, 0.35);
                    }

                    /* Header (unchanged) */
                    div[data-testid="stExpander"] .st-expanderHeader {
                        background: transparent;
                        color: #000000;
                        font-weight: 800;
                        font-size: 1.15rem;
                        padding: 0.9rem 1.2rem;
                        border-radius: 16px;
                        text-shadow: 0 1px 2px rgba(255, 255, 255, 0.4);
                    }

                    /* Body container (unchanged) */
                    div[data-testid="stExpander"] > div:first-child + div {
                        display: flex;
                        flex-direction: column;
                        gap: 1.2rem;
                        background: transparent;
                        padding: 1.2rem;
                        color: #0a0a0a;
                        font-weight: 600;
                    }

                    /* Inputs (unchanged) */
                    div[data-testid="stExpander"] input {
                        background-color: #ffffff;
                        color: #000000;
                        border: 1.5px solid #a0d3f5;
                        border-radius: 10px;
                        padding: 0.8rem;
                        font-size: 1rem;
                        font-weight: 600;
                        width: 100%;
                        box-shadow: inset 0 2px 4px rgba(0,0,0,0.08);
                        transition: all 0.2s ease;
                    }

                    div[data-testid="stExpander"] input:focus {
                        border-color: #4daaff;
                        box-shadow: 0 0 6px rgba(77, 170, 255, 0.5);
                        outline: none;
                    }

                    /* Sleek Button — black with white text, less padding & subtler 3D */
                    div[data-testid="stExpander"] button {
                        background-color: #000000;
                        color: #ffffff;
                        font-weight: 700;
                        font-size: 0.95rem;
                        border: none;
                        border-radius: 8px;
                        padding: 0.5rem 1rem;              /* reduced padding */
                        cursor: pointer;
                        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);  /* subtler shadow */
                        transition: background 0.2s ease, transform 0.2s ease;
                        text-shadow: none;                /* remove glow for crispness */
                    }

                    div[data-testid="stExpander"] button:hover {
                        background-color: #222222;        /* darker hover */
                        transform: translateY(-1px);      /* slight lift */
                        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
                    }
                    </style>
                """, unsafe_allow_html=True)

                # Add a footer with database info
                st.markdown(f"""
                    <div style="color: #ffffff; font-size: 0.9em;">
                        Connected to: <strong>{selected_database}.{selected_schema}</strong>
                    </div>
                """, unsafe_allow_html=True)

        # Call the fragment in your main app
        query_editor_fragment()
    elif st.session_state.selected_tab == "Warehouse":
        # st.markdown("### Warehouse Analysis")

        # CSS styles for KPI cards
        st.markdown("""
        <style>
            .kpi-card {
                background: #262626;
                border-radius: 10px;
                padding: 1.5rem;
                margin: 1rem 0;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .kpi-title {
                color: #4CAF50;
                font-size: 1.1rem;
                margin-bottom: 0.5rem;
            }
            .kpi-value {
                color: #fff;
                font-size: 2rem;
                font-weight: bold;
                margin: 0.5rem 0;
            }
            .kpi-subtext {
                color: #888;
                font-size: 0.9rem;
            }
        </style>
        """, unsafe_allow_html=True)

        def fetch_warehouse_kpis():
            queries = {
                'total_warehouses': """
                    SELECT COUNT(DISTINCT WAREHOUSE_NAME) 
                    FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_EVENTS_HISTORY
                    WHERE EVENT_STATE = 'STARTED';
                """,
                'avg_utilization': """
                    SELECT AVG(AVG_RUNNING) 
                    FROM snowflake.account_usage.warehouse_load_history 
                    WHERE START_TIME >= DATEADD(day, -30, CURRENT_DATE())
                """,
                'idle_time': """
                        SELECT SUM(DATEDIFF(seconds, START_TIME, END_TIME))/3600 
                        FROM snowflake.account_usage.warehouse_metering_history 
                        WHERE CREDITS_USED_COMPUTE < 0.1
                """,
                'credits_used': """
                    SELECT SUM(CREDITS_USED) 
                    FROM snowflake.account_usage.warehouse_metering_history 
                    WHERE START_TIME >= DATEADD(day, -30, CURRENT_DATE())
                """,
                'top_warehouse': """
                    SELECT WAREHOUSE_NAME, SUM(CREDITS_USED) AS total_credits
                    FROM snowflake.account_usage.warehouse_metering_history
                    GROUP BY WAREHOUSE_NAME
                    ORDER BY total_credits DESC
                    LIMIT 1
                """,
                'avg_queued_time': """
                    SELECT AVG(AVG_QUEUED_LOAD + AVG_QUEUED_PROVISIONING) 
                    FROM snowflake.account_usage.warehouse_load_history
                """,
                'minimized_warehouses': """
                    SELECT COUNT(*) FROM (
                        SELECT WAREHOUSE_NAME
                        FROM snowflake.account_usage.warehouse_metering_history
                        GROUP BY WAREHOUSE_NAME
                        HAVING SUM(CREDITS_USED) < 100
                    )
                """
            }
            
            kpi_data = {}
            for kpi, query in queries.items():
                try:
                    result = session.sql(query).collect()
                    if kpi == 'top_warehouse':
                        # Handle warehouse name and credits separately
                        if result:
                            warehouse_name = result[0][0]
                            total_credits = float(result[0][1])
                            kpi_data[kpi] = (warehouse_name, total_credits)
                        else:
                            kpi_data[kpi] = ('N/A', 0.0)
                    else:
                        # Convert numeric values to float
                        value = result[0][0] if result else None
                        kpi_data[kpi] = float(value) if value is not None else None
                except Exception as e:
                    st.error(f"Error fetching {kpi}: {e}")
                    kpi_data[kpi] = None
            return kpi_data

        # Dashboard layout
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                display: flex;
                justify-content: space-between;
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
                align-items: center;
            }}

            .workflow-text {{
                max-width: 40%;
                padding-right: 40px;
            }}

            .snowflake-title {{
                font-size: 64px;
                font-weight: 900;
                line-height: 1.1;
                letter-spacing: 0;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin: 0 0 20px 0;
            }}

            .heading-description {{
                font-size: 18px;
                color: #2e2e38;
                line-height: 1.6;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.9;
            }}

            .workflow-features {{
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 24px;
                width: 60%;
            }}

            .feature-block {{
                background: white;
                padding: 20px;
                border-radius: 12px;
                box-shadow: 0 4px 12px rgba(0,110,255,0.06);
                min-height: 200px;
                transition: transform 0.2s ease, box-shadow 0.2s ease;
                cursor: pointer;
                text-align: left;
            }}

            .feature-block:hover {{
                transform: translateY(-5px);
                box-shadow: 0 6px 20px rgba(0,110,255,0.15);
            }}

            .feature-block h4 {{
                font-size: 18px;
                font-weight: 700;
                color: #2e2e38;
                margin: 0 0 6px 0;
            }}

            .feature-block p {{
                font-size: 14px;
                color: #4a4a4a;
                line-height: 1.5;
                margin: 0;
            }}

            .feature-icon {{
                font-size: 38px;
                margin-bottom: 8px;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Warehouse Optimization Dashboard
                    </h1>
                    <p class="heading-description">
                        Gain visibility into warehouse performance and efficiency metrics. Track usage, identify bottlenecks, and cut costs in real-time.
                    </p>
                </div>
                <div class="workflow-features">
                    <div class="feature-block">
                        <div class="feature-icon">🏢</div>
                        <h4>Warehouse Overview</h4>
                        <p>Total active warehouses, utilization trends, and overall credit usage.</p>
                    </div>
                    <div class="feature-block">
                        <div class="feature-icon">🕒</div>
                        <h4>Efficiency Metrics</h4>
                        <p>Track idle hours and average queue time to minimize delays.</p>
                    </div>
                    <div class="feature-block">
                        <div class="feature-icon">💰</div>
                        <h4>Cost Drivers</h4>
                        <p>Identify the most expensive warehouses and opportunities to optimize.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Fetch data
        kpi_data = fetch_warehouse_kpis()

        # KPI cards in columns
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Total Warehouses</div>
                <div class="kpi-value">{kpi_data.get('total_warehouses', 'N/A')}</div>
                <div class="kpi-subtext">Active warehouses</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Idle Time (hrs)</div>
                <div class="kpi-value" style="color: {'#ff4b4b' if kpi_data.get('idle_time',0) > 50 else '#4CAF50'};">
                    {kpi_data.get('idle_time', 0):.1f}
                </div>
                <div class="kpi-subtext">Non-productive hours</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Avg Utilization</div>
                <div class="kpi-value">{kpi_data.get('avg_utilization', 0):.1f}%</div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {kpi_data.get('avg_utilization', 0)}%;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Avg Queued Time</div>
                <div class="kpi-value">{kpi_data.get('avg_queued_time', 0):.1f}s</div>
                <div class="kpi-subtext">Query wait time average</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Credits Used (30D)</div>
                <div class="kpi-value">{kpi_data.get('credits_used', 0):,.0f}</div>
                <div class="kpi-subtext">Total compute credits</div>
            </div>
            """, unsafe_allow_html=True)
            

            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Costly Warehouse</div>
                <div class="kpi-value" style="font-size: 1.5rem;">
                    {kpi_data.get('top_warehouse', ('N/A', 0))[0]}
                </div>
                <div class="kpi-subtext">{kpi_data.get('top_warehouse', ('', 0))[1]:,.1f} credits</div>
            </div>
            """, unsafe_allow_html=True)

        # Optimization recommendations
        
        st.write("Optimization Recommendations")

        if kpi_data.get('minimized_warehouses', 0) > 0:
            st.warning(f"**Underutilized Warehouses**: {kpi_data['minimized_warehouses']} warehouses below optimal usage threshold")

        if kpi_data.get('idle_time', 0) > 50:
            st.error("**High Idle Time**: Consider scaling down underutilized warehouses during off-peak hours")

        if kpi_data.get('avg_queued_time', 0) > 30:
            st.info("**Queue Times**: Scale up warehouse sizes or enable multi-clustering for busy warehouses")
        st.divider()       
        
        # Warehouse credits
        warehouse_data = fetch_warehouse_data()
        # chart = alt.Chart(warehouse_data).mark_bar().encode(
        #     x="WAREHOUSE_CREDITS:Q",
        #     y=alt.Y("WAREHOUSE_NAME:N", sort="-x"),
        #     color=alt.Color("WAREHOUSE_CREDITS:Q", scale=alt.Scale(scheme="blues"))
        # ).properties(height=500)
        # st.altair_chart(chart, use_container_width= True)
        col1,col2 = st.columns(2)
        with col1:
            import altair as alt

            st.markdown(
                "<h4 style='text-align: center; color: #00B4F0;'>Warehouse Credit Consumption</h4>",
                unsafe_allow_html=True
            )

            if not warehouse_data.empty:
                bar = alt.Chart(warehouse_data).mark_bar(
                    cornerRadius=5,
                    stroke='#262730',
                    strokeWidth=0.3
                ).encode(
                    x=alt.X("WAREHOUSE_CREDITS:Q", title="Credits Consumed"),
                    y=alt.Y("WAREHOUSE_NAME:N", sort="-x", title="Warehouse Name"),
                    color=alt.Color("WAREHOUSE_CREDITS:Q",
                                    scale=alt.Scale(scheme="purples"),
                                    legend=None)
                )

                # Add text labels **inside** bars, aligned right
                text = alt.Chart(warehouse_data).mark_text(
                    align='right',
                    baseline='middle',
                    dx=-5, 
                    color='black',
                    angle=90,
                    fontSize=12
                ).encode(
                    x=alt.X("WAREHOUSE_CREDITS:Q"),
                    y=alt.Y("WAREHOUSE_NAME:N", sort="-x"),
                    text=alt.Text("WAREHOUSE_CREDITS:Q", format=",.1f")
                )

                # Combine bar and text
                chart = (bar + text).properties(height=500)

                st.altair_chart(chart, use_container_width=True)
            else:
                st.warning("No warehouse data found!")


        def get_bytes_spilled():
            query = """
            SELECT SUM(BYTES_SPILLED_TO_REMOTE_STORAGE) AS TOTAL_BYTES_SPILLED
            FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
            WHERE BYTES_SPILLED_TO_REMOTE_STORAGE IS NOT NULL;
            """
            df = session.sql(query).to_pandas()
            return df["TOTAL_BYTES_SPILLED"].iloc[0] if not df.empty else 0
        
        # Function to get QUEUED_LOAD
        def get_queued_load():
            query = """
            SELECT COUNT(*) AS QUEUED_LOAD_COUNT
            FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
            WHERE QUEUED_OVERLOAD_TIME > 0;
            """
            df = session.sql(query).to_pandas()
            return df["QUEUED_LOAD_COUNT"].iloc[0] if not df.empty else 0
        
        # Idle time
        idle_data = fetch_idle_time()
        
        with col2:

         st.markdown("<h4 style='text-align:center;color:#00B4F0;'>Idle Time For Warehouse</h4>",unsafe_allow_html=True)
         if not idle_data.empty:
            # Convert to pie chart format
            pie = alt.Chart(idle_data.reset_index()).mark_arc(
                innerRadius=50,  # Makes it a donut chart (optional)
                outerRadius=150,
                stroke="#ffffff",
                strokeWidth=1
            ).encode(
                theta=alt.Theta("IDLE_TIME_PERCENTAGE:Q", title="Idle Time %"),
                color=alt.Color("WAREHOUSE_NAME:N", 
                            scale=alt.Scale(scheme="tableau20"),
                            legend=alt.Legend(title="Warehouses", 
                                            orient="right")),
                tooltip=["WAREHOUSE_NAME", "IDLE_TIME_PERCENTAGE"]
            ).properties(
                height=500,
                width=530,
            ).configure_legend(
                labelFontSize=12,
                titleFontSize=14
            ).configure_title(
                fontSize=16,
                anchor="middle"
            )

            st.altair_chart(pie,use_container_width=True)
         else:
            st.warning("No idle time data available!")
                
        bytes_spilled = get_bytes_spilled()
        queued_load = get_queued_load()
        
        # Create two columns to align messages side by side
        col1, col2 = st.columns(2)
        
        # Alert for Bytes Spilled
        with col1:
            if bytes_spilled > 0:
                st.warning(f"⚠️ {bytes_spilled} Bytes spilled to remote storage! Consider optimizing your queries.")
            else:
                st.info("ℹ️ No Bytes spilled to remote storage! You have room to scale down your warehouses.")
        
        # Alert for QUEUED_LOAD
        with col2:
            if queued_load > 0:
                st.warning(f"⚠️ {queued_load} queries are QUEUED_LOAD. Consider increasing warehouse size.")
            else:
                st.info("ℹ️ All looks good! No QUEUED_LOAD on any warehouse!")
        
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                display: flex;
                justify-content: space-between;
                padding: 32px 48px;
                background: #f9fbff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
                align-items: center;
            }}

            .workflow-text {{
                max-width: 40%;
                padding-right: 40px;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1.1;
                letter-spacing: -1px;
                background: linear-gradient(45deg, #00bfff 20%, #0066ff 80%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin: 0 0 20px 0;
            }}

            .heading-description {{
                font-size: 18px;
                color: #333;
                line-height: 1.6;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.95;
            }}

            .workflow-features {{
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 24px;
                width: 60%;
            }}

            .feature-block {{
                background: white;
                padding: 20px;
                border-radius: 12px;
                box-shadow: 0 4px 14px rgba(0,110,255,0.08);
                min-height: 200px;
                transition: transform 0.2s ease, box-shadow 0.2s ease;
                cursor: pointer;
                text-align: left;
            }}

            .feature-block:hover {{
                transform: translateY(-4px);
                box-shadow: 0 6px 20px rgba(0,110,255,0.2);
            }}

            .feature-block h4 {{
                font-size: 17px;
                font-weight: 700;
                color: #2e2e38;
                margin: 12px 0 6px 0;
            }}

            .feature-block p {{
                font-size: 14px;
                color: #4a4a4a;
                line-height: 1.5;
                margin: 0;
            }}

            .feature-icon {{
                font-size: 36px;
                margin-bottom: 6px;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Bytes Spilled to Local Storage
                    </h1>
                    <p class="heading-description">
                        Monitor warehouse memory performance by tracking data spilled to local storage. Excessive spilling may indicate suboptimal memory allocation or inefficient query execution.
                    </p>
                </div>
                <div class="workflow-features">
                    <div class="feature-block">
                        <div class="feature-icon">📦</div>
                        <h4>Warehouse Memory Spills</h4>
                        <p>Understand which warehouses are spilling bytes to local storage most frequently.</p>
                    </div>
                    <div class="feature-block">
                        <div class="feature-icon">⚙️</div>
                        <h4>Performance Bottlenecks</h4>
                        <p>Identify inefficient queries or under-provisioned warehouses leading to memory overflow.</p>
                    </div>
                    <div class="feature-block">
                        <div class="feature-icon">📉</div>
                        <h4>Optimization Opportunities</h4>
                        <p>Use insights to reconfigure warehouses and minimize future byte spilling.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
                
        import streamlit as st
        from datetime import datetime, timedelta

        @st.fragment
        def bytes_spilled_widget():
            # Date range selector
            col_bytes1, col_bytes2 = st.columns(2)
            with col_bytes1:
                bytes_start = st.date_input("Start Date", datetime.now() - timedelta(days=7), key="bytes_start")
            with col_bytes2:
                bytes_end = st.date_input("End Date", datetime.now(), key="bytes_end")

            # Query
            bytes_spilled_query = f"""
            SELECT 
                    WAREHOUSE_NAME,
                    SUM(BYTES_SPILLED_TO_LOCAL_STORAGE) AS TOTAL_BYTES_SPILLED
                FROM 
                    SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                WHERE 
                    START_TIME BETWEEN '{bytes_start}' AND '{bytes_end}'
                    AND WAREHOUSE_NAME IS NOT NULL 
                    AND WAREHOUSE_NAME NOT LIKE 'COMPUTE_SERVICE_WH_USER_TASKS_POOL_%'
                GROUP BY 
                    WAREHOUSE_NAME
                ORDER BY 
                    TOTAL_BYTES_SPILLED DESC;
            """

            bytes_spilled_df = session.sql(bytes_spilled_query).to_pandas()

            if not bytes_spilled_df.empty:
                bytes_spilled_df['TOTAL_BYTES_SPILLED_MB'] = bytes_spilled_df['TOTAL_BYTES_SPILLED'] / (1024 * 1024)

                st.dataframe(
                    bytes_spilled_df[['WAREHOUSE_NAME', 'TOTAL_BYTES_SPILLED_MB']],
                    column_config={
                        "WAREHOUSE_NAME": "Warehouse Name",
                        "TOTAL_BYTES_SPILLED_MB": st.column_config.NumberColumn(
                            "Total Bytes Spilled (MB)",
                            format="%.2f MB",
                            help="Total bytes spilled to local storage by this warehouse"
                        )
                    },
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("ℹ️ No data found for bytes spilled to local storage.")

        # Call the widget
        bytes_spilled_widget()

    # Continue with other tabs as needed...
  #conn = Session.builder.getOrCreate()

    elif st.session_state.selected_tab == "Query":
        df = fetch_query_execution_data()
        df_db = fetch_query_execution_by_database()
#------------ query by users ----------------------
    # 🔹 Define Bar Chart with Custom Colors
        st.markdown("""
        <style>
            .kpi-card {
                background: blue;
                border-radius: 10px;
                padding: 1.5rem;
                margin: 1rem 0;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .kpi-title {
                color: white;
                font-size: 1.3rem;
                margin-bottom: 0.5rem;
            }
            .kpi-value {
                color: #fff;
                font-size: 2rem;
                font-weight: bold;
                margin: 0.5rem 0;
            }
            .kpi-subtext {
                color: black;
                font-size: 0.9rem;
            }
            .red-alert { color: #ff4b4b !important; }
            .green-alert { color: #4CAF50 !important; }
        </style>
        """, unsafe_allow_html=True)

        def fetch_query_kpis():
            queries = {
                'total_queries': """
                    SELECT COUNT(*) 
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE START_TIME >= DATEADD(day, -7, CURRENT_DATE());
                """,
                'total_cost': """
                    SELECT SUM(CREDITS_USED_CLOUD_SERVICES) 
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE START_TIME >= DATEADD(month, -1, CURRENT_DATE());
                """,
                'most_expensive_query': """
                    SELECT QUERY_TEXT, USER_NAME, CREDITS_USED_CLOUD_SERVICES
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    ORDER BY CREDITS_USED_CLOUD_SERVICES DESC
                    LIMIT 1;
                """,
                'avg_execution_time': """
                    SELECT AVG(EXECUTION_TIME)/1000 
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE EXECUTION_STATUS = 'SUCCESS';
                """,
                'high_scans': """
                    SELECT COUNT(*)
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE BYTES_SCANNED > 1e9;  
                """,
                'cache_usage': """
                    SELECT COUNT(*) 
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE BYTES_SCANNED > 0;
                """,
                'inefficient_joins': """
                    SELECT COUNT(*)
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE PARTITIONS_SCANNED > PARTITIONS_TOTAL * 0.5;
                """
            }
            
            kpi_data = {}
            for kpi, query in queries.items():
                try:
                    result = session.sql(query).collect()
                    if kpi == 'most_expensive_query':
                        kpi_data[kpi] = result[0] if result else ('N/A', 'N/A', 0)
                    else:
                        kpi_data[kpi] = float(result[0][0]) if result else 0
                except Exception as e:
                    st.error(f"Error fetching {kpi}: {e}")
                    kpi_data[kpi] = 0
            return kpi_data

        # Dashboard layout
        icon_base64 = image_to_base64("images/tasks.png")

        st.markdown(
            f"""
            <style>
            .workflow-container {{
                display: flex;
                justify-content: space-between;
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
                align-items: center;
            }}

            .workflow-text {{
                max-width: 40%;
                padding-right: 40px;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}

            .heading-description {{
                font-size: 18px;
                color: #2e2e38;
                line-height: 1.5;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.9;
            }}

            .workflow-features {{
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 24px;
                width: 60%;
            }}

            .feature-block {{
                background: white;
                padding: 16px;
                border-radius: 12px;
                box-shadow: 0 4px 12px rgba(0,110,255,0.06);
                min-height: 180px;
                transition: transform 0.2s ease, box-shadow 0.2s ease;
                cursor: pointer;
            }}

            .feature-block:hover {{
                transform: translateY(-5px);
                box-shadow: 0 6px 20px rgba(0,110,255,0.15);
            }}

            .feature-block img {{
                width: 48px;
                height: 48px;
                margin-bottom: 2px;
            }}

            .feature-block h4 {{
                font-size: 16px;
                font-weight: 700;
                color: #2e2e38;
                margin: 0 0 4px 0;
            }}

            .feature-block p {{
                font-size: 14px;
                color: #666;
                line-height: 1.4;
                margin: 0;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Query Consumption Dashboard
                    </h1>
                    <p class="heading-description">
                        Visualize and break down Snowflake query usage to identify patterns, control costs, and ensure performance. Gain comprehensive insights into credit usage, execution time, and resource allocation per query.
                    </p>
                </div>
                <div class="workflow-features">
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                        <h4>Detailed Breakdown</h4>
                        <p>View granular data on query execution by warehouse, role, and user to understand impact.</p>
                    </div>
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Analytics Icon">
                        <h4>Efficiency Metrics</h4>
                        <p>Analyze query durations, scanned data, and credit consumption to highlight optimization areas.</p>
                    </div>
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Trends Icon">
                        <h4>Historical Trends</h4>
                        <p>Track and compare usage over time to detect anomalies and ensure efficient resource scaling.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Fetch data
        kpi_data = fetch_query_kpis()

        # KPI cards
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Total Queries (7D)</div>
                <div class="kpi-value">{kpi_data.get('total_queries', 0):,.0f}</div>
                <div class="kpi-subtext">Total executed queries</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Avg Execution Time</div>
                <div class="kpi-value { 'red-alert' if kpi_data.get('avg_execution_time',0) > 30 else 'green-alert' }">
                    {kpi_data.get('avg_execution_time', 0):.1f}s
                </div>
                <div class="kpi-subtext">Query performance average</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Total Cost (30D)</div>
                <div class="kpi-value">${kpi_data.get('total_cost', 0)*3:.2f}</div>
                <div class="kpi-subtext">Estimated cloud services cost</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> High Scans</div>
                <div class="kpi-value { 'red-alert' if kpi_data.get('high_scans',0) > 10 else 'green-alert' }">
                    {kpi_data.get('high_scans', 0)}
                </div>
                <div class="kpi-subtext">1GB+ scan queries</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Costliest Query</div>
                <div class="kpi-value" style="font-size: 1.2rem;">
                    ${kpi_data.get('most_expensive_query', ('','',0))[2]*3:.2f}
                </div>
                <div class="kpi-subtext">
                    User: {kpi_data.get('most_expensive_query', ('','N/A',0))[1]}<br>
                    {kpi_data.get('most_expensive_query', ('','',0))[0][:50]}...
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title"> Cache Usage</div>
                <div class="kpi-value">
                    {kpi_data.get('cache_usage',0)/kpi_data.get('total_queries',1)*100:.1f}%
                </div>
                <div class="kpi-subtext">Result cache utilization</div>
            </div>
            """,unsafe_allow_html=True)

        # Recommendations & Charts
        st.markdown("---")
        col_left, col_right = st.columns([2, 3])

        with col_left:
            st.markdown(
                f"""
                <style>
                .workflow-container {{
                    padding: 32px 48px;
                    background: #f8f9ff;
                    font-family: 'Inter', sans-serif;
                    margin: 24px 0;
                }}

                .workflow-text {{
                    max-width: 100%;
                }}

                .snowflake-title {{
                    font-size: 56px;
                    font-weight: 800;
                    line-height: 1;
                    margin: 0 0 16px 0;
                    letter-spacing: -1.2px;
                    background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;   
                }}
                </style>

                <div class="workflow-container">
                    <div class="workflow-text">
                        <h1 class="snowflake-title">
                         Optimization-Recommendations
                        </h1>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )          
            if kpi_data.get('inefficient_joins', 0) > 0:
                st.error(f"**Inefficient Scans**: {kpi_data['inefficient_joins']} queries scanning >50% partitions")
            
            if kpi_data.get('high_scans', 0) > 10:
                st.warning("**Large Scans**: Consider optimizing queries with excessive data scanning")
            
            if kpi_data.get('cache_usage', 0)/kpi_data.get('total_queries', 1) < 0.2:
                st.info("**Cache Utilization**: Increase result cache usage by reusing similar queries")
#------------------------------------------------------------------------------------------------------------------

            import altair as alt

            # Base horizontal bar chart
            bar = alt.Chart(df).mark_bar(
                cornerRadius=4,
                stroke='black',
                strokeWidth=0.2
            ).encode(
                x=alt.X("QUERIES_EXECUTED:Q", title="Queries Executed"),
                y=alt.Y("USER_NAME:N", title="User Name", sort="-x"),
                color=alt.condition(
                    alt.datum.USER_NAME == "KAMAKSHISHARMA", 
                    alt.value("red"),
                    alt.value("purple")
                ),
                tooltip=["USER_NAME", "QUERIES_EXECUTED"]
            )

            # Text labels on bars
            text = alt.Chart(df).mark_text(
                align='left',
                baseline='middle',
                dx=4,  # Small shift right
                color='black',  # Font color
                fontSize=12,
                font='Segoe UI',  # Optional: modern clean font
                angle=0  # Horizontal orientation
            ).encode(
                x=alt.X("QUERIES_EXECUTED:Q"),
                y=alt.Y("USER_NAME:N", sort="-x"),
                text=alt.Text("QUERIES_EXECUTED:Q", format=",.0f")
            )

            # Combine bar and labels
            chart = (bar + text).properties(
                width=800,
                height=500,
                title=alt.TitleParams(
                    text="Queries by Users (Last 30 Days)",
                    fontSize=18,
                    fontWeight="bold",
                    font="Segoe UI",
                    color="#00B4F0",
                    align="center",
                    anchor="middle"
                )
            )


    
        #st.altair_chart(chart, use_container_width=True)
#---------------- query by database --------------------------
        df_db = fetch_query_execution_by_database()
        db_chart = alt.Chart(df_db).mark_bar().encode(
            x=alt.X("QUERIES_EXECUTED:Q", title="Queries Executed"),
            y=alt.Y("DATABASE_NAME:N", title="Database Name", sort="-x"),
            color=alt.Color("QUERIES_EXECUTED:Q", scale=alt.Scale(scheme="redpurple")),
            tooltip=["DATABASE_NAME", "QUERIES_EXECUTED"]
        ).properties(
            width=800,
            height=500,
            title=alt.TitleParams(
                text="Queries by Database (Last 30 Days)", 
                fontSize=18,
                fontWeight="bold",
                color="00B4F0",
                align="center"
            )
        )

        col1, col2 = st.columns(2)
        with col1: 
            st.altair_chart(chart, use_container_width=True)
        with col2:
             st.altair_chart(db_chart, use_container_width=True)

        # st.info(" Showing the most recent 50 executed queries in the database.")
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;   
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Latest 50 Queries in Last 30 Days
                    </h1>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        import streamlit as st
        import datetime

        @st.fragment
        def query_filter_widget(session):
            st.subheader("Query Filters")

            # Default date range (last 30 days)
            default_end = datetime.date.today()
            default_start = default_end - datetime.timedelta(days=30)
            date_range = st.date_input("Select Date Range (Start to End):", [default_start, default_end], key="query_date_range")

            # Load initial data to populate user/warehouse options
            initial_df = session.sql("""
                SELECT 
                    USER_NAME,
                    WAREHOUSE_NAME
                FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                WHERE 
                    START_TIME >= DATEADD(DAY, -30, CURRENT_TIMESTAMP)
                    AND USER_NAME NOT IN ('APP_USER', 'SERVICE_ACCOUNT')
                    AND WAREHOUSE_NAME NOT LIKE 'COMPUTE_SERVICE_WH_USER_TASKS_POOL_%'
                    AND DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
                LIMIT 1000
            """).to_pandas()

            # Query count filter
            num_queries = st.selectbox("Select number of queries to display:", [10, 25, 50, 100], index=2, key="num_queries_limit")

            # Filter selections
            user_filter = st.selectbox("Filter by User:", ["All"] + sorted(initial_df["USER_NAME"].dropna().unique().tolist()), key="user_filter")
            warehouse_filter = st.selectbox("Filter by Warehouse:", ["All"] + sorted(initial_df["WAREHOUSE_NAME"].dropna().unique().tolist()), key="warehouse_filter")

            # WHERE clause builder
            def build_filter_clause():
                clauses = [
                    f"START_TIME >= TO_TIMESTAMP('{date_range[0]}')",
                    f"START_TIME <= TO_TIMESTAMP('{date_range[1]} 23:59:59')",
                    "USER_NAME NOT IN ('APP_USER', 'SERVICE_ACCOUNT')",
                    "WAREHOUSE_NAME NOT LIKE 'COMPUTE_SERVICE_WH_USER_TASKS_POOL_%'",
                    "DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')"
                ]
                if user_filter != "All":
                    clauses.append(f"USER_NAME = '{user_filter}'")
                if warehouse_filter != "All":
                    clauses.append(f"WAREHOUSE_NAME = '{warehouse_filter}'")
                return " AND ".join(clauses)

            # Query with filters and limit
            def fetch_latest_queries(limit):
                where_clause = build_filter_clause()
                query = f"""
                SELECT 
                    QUERY_ID,
                    USER_NAME,
                    WAREHOUSE_NAME,
                    DATABASE_NAME,
                    SCHEMA_NAME,
                    QUERY_TEXT,
                    START_TIME,
                    END_TIME,
                    TOTAL_ELAPSED_TIME / 1000 AS EXECUTION_TIME_SEC,
                    BYTES_SCANNED,
                    CREDITS_USED_CLOUD_SERVICES,
                    ERROR_MESSAGE
                FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                WHERE {where_clause}
                ORDER BY START_TIME DESC
                LIMIT {limit};
                """
                return session.sql(query).to_pandas()

            # Custom CSS
            st.markdown("""
            <style>
                .stDataFrame div[data-testid="stElementToolbar"] { display: none !important; }
                .dataframe thead th {
                    background-color: black !important;
                    color: white !important;
                    font-weight: bold !important;
                }
                .dataframe tbody tr:hover {
                    background-color: #363636 !important;
                }
            </style>
            """, unsafe_allow_html=True)

            # Fetch and display data
            df = fetch_latest_queries(num_queries)
            st.dataframe(
                df,
                use_container_width=True,
                column_config={
                    "QUERY_TEXT": st.column_config.TextColumn(
                        "Query Text",
                        help="Full SQL query text",
                        width="large"
                    )
                },
                hide_index=True
            )

        # Call the widget (pass your session object here)
        query_filter_widget(session)

        #----------- max time interval --------------------------------
        
        # Function to fetch schema dependencies
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;   
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Peak Query Execution Times in the last 7 Days
                    </h1>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )         
                # Define a function to fetch data from Snowflake
        import streamlit as st
        import pandas as pd

        # ------------------- Session State Initialization -------------------
        if 'selected_metric' not in st.session_state:
            st.session_state.selected_metric = "Query Count"

        # ------------------- Metric Selector -------------------
        def metric_selector():
            st.session_state.selected_metric = st.selectbox(
                "Select a Metric to View:",
                ("Query Count", "Warehouse Activation Time", "Computation Cost"),
                key="metric_selector"
            )

        # ------------------- Cached SQL Queries -------------------
        @st.cache_data(ttl=3600, show_spinner=False)
        def get_query_count_df():
            query = """
                WITH QueryBuckets AS (
                    SELECT 
                        DATE(CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) AS USAGE_DATE,
                        CASE 
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 0 AND 3 THEN '00:00 - 04:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 4 AND 7 THEN '04:00 - 08:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 8 AND 11 THEN '08:00 - 12:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 12 AND 15 THEN '12:00 - 16:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 16 AND 19 THEN '16:00 - 20:00'
                            ELSE '20:00 - 00:00'
                        END AS TIME_BUCKET,
                        COUNT(*) AS QUERY_COUNT
                    FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
                    WHERE START_TIME >= CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', CURRENT_DATE - INTERVAL '7 DAYS')
                    AND USER_NAME NOT IN ('APP_USER', 'SERVICE_ACCOUNT')
                    AND DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
                    GROUP BY USAGE_DATE, TIME_BUCKET
                )
                SELECT USAGE_DATE, TIME_BUCKET, QUERY_COUNT
                FROM QueryBuckets
                ORDER BY USAGE_DATE DESC, TIME_BUCKET;
            """
            return session.sql(query).to_pandas()

        @st.cache_data(ttl=3600, show_spinner=False)
        def get_warehouse_activation_df():
            query = """
                WITH WarehouseUsage AS (
                    SELECT 
                        DATE(CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) AS USAGE_DATE,
                        CASE 
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 0 AND 3 THEN '00:00 - 04:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 4 AND 7 THEN '04:00 - 08:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 8 AND 11 THEN '08:00 - 12:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 12 AND 15 THEN '12:00 - 16:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 16 AND 19 THEN '16:00 - 20:00'
                            ELSE '20:00 - 00:00'
                        END AS TIME_BUCKET,
                        SUM(DATEDIFF(SECOND, START_TIME, END_TIME))/3600 AS WAREHOUSE_ACTIVE_HOURS
                    FROM snowflake.account_usage.warehouse_metering_history
                    WHERE CREDITS_USED_COMPUTE >= 0.1
                    AND START_TIME >= CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', CURRENT_DATE - INTERVAL '7 DAYS')
                    GROUP BY USAGE_DATE, TIME_BUCKET
                )
                SELECT USAGE_DATE, TIME_BUCKET, WAREHOUSE_ACTIVE_HOURS
                FROM WarehouseUsage
                ORDER BY USAGE_DATE DESC, TIME_BUCKET;
            """
            return session.sql(query).to_pandas()

        @st.cache_data(ttl=3600, show_spinner=False)
        def get_computation_cost_df():
            query = """
                WITH WarehouseUsage AS (
                    SELECT 
                        DATE(CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) AS USAGE_DATE,
                        CASE 
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 0 AND 3 THEN '00:00 - 04:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 4 AND 7 THEN '04:00 - 08:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 8 AND 11 THEN '08:00 - 12:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 12 AND 15 THEN '12:00 - 16:00'
                            WHEN EXTRACT(HOUR FROM CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', START_TIME)) BETWEEN 16 AND 19 THEN '16:00 - 20:00'
                            ELSE '20:00 - 00:00'
                        END AS TIME_BUCKET,
                        SUM(CREDITS_USED) AS COMPUTATION_CREDITS
                    FROM snowflake.account_usage.warehouse_metering_history
                    WHERE CREDITS_USED_COMPUTE >= 0.1
                    AND START_TIME >= CONVERT_TIMEZONE('America/Los_Angeles', 'Asia/Kolkata', CURRENT_DATE - INTERVAL '7 DAYS')
                    GROUP BY USAGE_DATE, TIME_BUCKET
                )
                SELECT USAGE_DATE, TIME_BUCKET, COMPUTATION_CREDITS
                FROM WarehouseUsage
                ORDER BY USAGE_DATE DESC, TIME_BUCKET;
            """
            return session.sql(query).to_pandas()

        # ------------------- Metric Display Fragment -------------------
        @st.fragment
        def display_metric_data():
            selected = st.session_state.get("selected_metric", "Query Count")
            st.markdown(f"### Data for Selected Metric: {selected}")
            
            if selected == "Query Count":
                df = get_query_count_df()
            elif selected == "Warehouse Activation Time":
                df = get_warehouse_activation_df()
            elif selected == "Computation Cost":
                df = get_computation_cost_df()
            
            st.dataframe(df, use_container_width=True, hide_index=True)

        # ------------------- Run Components -------------------
        metric_selector()
        display_metric_data()

# Streamlit Page Title
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;   
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        DDL And DML Tracking Dashboard
                    </h1>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        #st.subheader("Monitor Schema Dependencies and Data Modifications")
        
        # Function to fetch schema dependencies from OBJECT_DEPENDENCIES
        def fetch_schema_dependencies():
            query = """
                SELECT 
                    REFERENCING_OBJECT_NAME AS OBJECT_NAME,
                    REFERENCING_OBJECT_DOMAIN AS OBJECT_DOMAIN,
                    REFERENCING_DATABASE AS OBJECT_DATABASE,
                    REFERENCING_SCHEMA AS SCHEMA_NAME, 
                    DEPENDENCY_TYPE 
                   
                FROM SNOWFLAKE.ACCOUNT_USAGE.OBJECT_DEPENDENCIES
                WHERE REFERENCING_DATABASE  NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
                ORDER BY REFERENCING_OBJECT_NAME;
            """
            return session.sql(query).to_pandas()
       
        # Fetch Data
        schema_df = fetch_schema_dependencies()
      
        # Display Data for Schema Dependencies
       
        st.markdown("<h4 style='color:#00B4F0;'>Schema Dependencies (DDL)</h4>",unsafe_allow_html=True)
        if not schema_df.empty:
                st.dataframe(schema_df)
       # st.subheader("Monitor Schema Dependencies Based on OBJECT_DOMAIN")
        
        # Fetch data
        df_dependencies = fetch_schema_dependencies()
        

        if not df_dependencies.empty:
            st.markdown(
                f"""
                <style>
                .workflow-container {{
                    padding: 32px 48px;
                    background: #f8f9ff;
                    font-family: 'Inter', sans-serif;
                    margin: 24px 0;
                }}

                .workflow-text {{
                    max-width: 100%;
                }}

                .snowflake-title {{
                    font-size: 56px;
                    font-weight: 800;
                    line-height: 1;
                    margin: 0 0 16px 0;
                    letter-spacing: -1.2px;
                    background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;   
                }}
                </style>

                <div class="workflow-container">
                    <div class="workflow-text">
                        <h1 class="snowflake-title">
                            Schema Dependency by Object Domain
                        </h1>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )            

            with stylable_container(
                    key="reclustered-chart",
                    css_styles="""
                        {
                        background: #1A1D24;                     /* Match chart background color */
                        padding: 2rem;                           /* Adjusted padding for chart */
                        border-radius: 20px;                     /* Match chart corner radius */
                        width: 1300px;                            /* Slightly wider than chart width */
                        margin: 2rem auto;                       /* Centered with vertical spacing */
                        box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                                    0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                        border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                        overflow: hidden;                        /* Ensure chart stays within card */
                        position: relative;                     /* For potential overlay effects */
                        transition: all 0.3s ease;              /* Smooth transition for hover effect */
                        }
                        /* Hover effect */
                        .chart-card:hover {
                            transform: translateY(-5px);
                            box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                        0 12px 24px rgba(0,0,0,0.3);
                            transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                        }
                    """
            ):
                domain_summary = df_dependencies["OBJECT_DOMAIN"].value_counts().reset_index()
                domain_summary.columns = ["Object Domain", "Count"]

                # Define custom color scale (excluding blue)
                custom_colors = ['#FF6B6B', '#F4A261', '#6D597A', '#43AA8B', '#FFB4A2']

                bar_chart = alt.Chart(domain_summary).mark_bar().encode(
                    x=alt.X("Object Domain:N", sort="-y", axis=alt.Axis(labelColor='white', titleColor='white')),
                    y=alt.Y("Count:Q", axis=alt.Axis(labelColor='white', titleColor='white')),
                    color=alt.Color("Object Domain:N", scale=alt.Scale(range=custom_colors)),
                    tooltip=["Object Domain", "Count"]
                ).properties(
                    width=1200,  # Set width manually for centering
                    height=450
                ).configure(
                    background='#1A1D24',
                    axis=alt.AxisConfig(labelColor='white', titleColor='white'),
                    legend=alt.LegendConfig(labelColor='white', titleColor='white')
                )

                st.markdown("<div style='display: flex; justify-content: center;'>", unsafe_allow_html=True)
                st.altair_chart(bar_chart, use_container_width=False)
                st.markdown("</div>", unsafe_allow_html=True)
            
        
            # Display raw data
            #st.subheader("📋 Detailed Schema Dependencies")
           # st.dataframe(df_dependencies, use_container_width=True)
            
            st.info("🔍 Analyze schema dependencies categorized by object domains.")
        
        else:
            st.success("No schema dependencies found.")


    #--------------- Data for DML Changes----------------
        
        
        st.header("DML Tracking Dashboard")
        st.subheader("Monitor Insert, Update, Delete, and Merge operations")

        # Operation type filter
        operation_filter = st.multiselect(
            "Filter by Operation Type:",
            ["INSERT", "UPDATE", "DELETE", "MERGE"],
            default=["INSERT", "UPDATE", "DELETE", "MERGE"]
        )

        # Function to fetch filtered DML queries
        def fetch_dml_queries():
            filters = [
                "START_TIME >= DATEADD(DAY, -30, CURRENT_TIMESTAMP)",
                "USER_NAME NOT IN ('APP_USER', 'SERVICE_ACCOUNT')",
                "DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')"
            ]

            # Operation clause based on selected filters
            operation_clauses = []
            if "INSERT" in operation_filter:
                operation_clauses.append("QUERY_TEXT LIKE 'INSERT%'")
            if "UPDATE" in operation_filter:
                operation_clauses.append("QUERY_TEXT LIKE 'ALTER%'")
            if "DELETE" in operation_filter:
                operation_clauses.append("QUERY_TEXT LIKE 'DELETE%'")
            if "MERGE" in operation_filter:
                operation_clauses.append("QUERY_TEXT LIKE 'MERGE%'")

            if operation_clauses:
                filters.append(f"({' OR '.join(operation_clauses)})")
            else:
                filters.append("1=0")  # If no operation selected, return nothing

            where_clause = " AND ".join(filters)

            query = f"""
            SELECT 
                QUERY_ID, 
                USER_NAME, 
                WAREHOUSE_NAME, 
                EXECUTION_TIME, 
                TOTAL_ELAPSED_TIME / 1000 AS EXECUTION_TIME_SEC,
                CREDITS_USED_CLOUD_SERVICES AS CREDITS_USED,
                QUERY_TEXT,
                CASE 
                    WHEN QUERY_TEXT LIKE 'INSERT%' THEN 'INSERT'
                    WHEN QUERY_TEXT LIKE 'ALTER%' THEN 'UPDATE'
                    WHEN QUERY_TEXT LIKE 'DELETE%' THEN 'DELETE'
                    WHEN QUERY_TEXT LIKE 'MERGE%' THEN 'MERGE'
                END AS OPERATION_TYPE
            FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
            WHERE {where_clause}
            ORDER BY START_TIME DESC
            LIMIT 100;
            """
            return session.sql(query).to_pandas()

        # Fetch and display
        df = fetch_dml_queries()

        if not df.empty:
            st.dataframe(df, use_container_width=True)
        else:
            st.warning("No DML queries found for the selected operation types.")

            st.markdown(
                f"""
                <style>
                .workflow-container {{
                    padding: 32px 48px;
                    background: #f8f9ff;
                    font-family: 'Inter', sans-serif;
                    margin: 24px 0;
                }}

                .workflow-text {{
                    max-width: 100%;
                }}

                .snowflake-title {{
                    font-size: 56px;
                    font-weight: 800;
                    line-height: 1;
                    margin: 0 0 16px 0;
                    letter-spacing: -1.2px;
                    background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;   
                }}
                </style>

                <div class="workflow-container">
                    <div class="workflow-text">
                        <h1 class="snowflake-title">
                            Summary of DML Operations in Last 30 Days
                        </h1>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            with stylable_container(
            key="DML-donut",
            css_styles="""
                {
                background: #1A1D24;                     /* Match chart background color */
                padding: 2rem;                           /* Adjusted padding for chart */
                border-radius: 20px;                     /* Match chart corner radius */
                width: 1300px;                            /* Slightly wider than chart width */
                margin: 2rem auto;                       /* Centered with vertical spacing */
                box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                            0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                overflow: hidden;                        /* Ensure chart stays within card */
                position: relative;                     /* For potential overlay effects */
                transition: all 0.3s ease;              /* Smooth transition for hover effect */
                }
                /* Hover effect */
                .chart-card:hover {
                    transform: translateY(-5px);
                    box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                0 12px 24px rgba(0,0,0,0.3);
                    transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                }
            """
            ):
                summary = df["OPERATION_TYPE"].value_counts().reset_index()
                summary.columns = ["Operation Type", "Count"]
                
                custom_colors = ['#FF6B6B', '#F4A261', '#6D597A', '#43AA8B']  # Red, orange, muted purple, teal

                st.markdown("<h5 style='color:#00b4f0';>DML Operation Types (Last 30 Days)</h5>",unsafe_allow_html=True)

                # Create Pie Chart
                fig = px.pie(
                    summary,
                    names='Operation Type',
                    values='Count',
                    hole=0.4,  # for donut chart look (optional)
                )

                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),  # text color for all chart labels
                    legend=dict(
                        font=dict(color='white'),
                        bgcolor='rgba(0,0,0,0)'  # transparent legend background
                    )
                )

                st.plotly_chart(fig, use_container_width=False)  
        
            # Add a warning message for review
            st.warning("🔍 Review recent DML queries for data modifications.")

    elif st.session_state.selected_tab == "Autoclustering":
        def fetch_clustering_metrics():
            """Fetch auto-clustering metrics from Snowflake"""
            query = """
            SELECT 
                TABLE_NAME,
                DATABASE_NAME,
                SCHEMA_NAME,
                DATE(START_TIME) AS CLUSTER_DATE,
                SUM(NUM_BYTES_RECLUSTERED) AS TOTAL_BYTES,
                SUM(NUM_ROWS_RECLUSTERED) AS TOTAL_ROWS,
                COUNT(*) AS OPERATIONS_COUNT
            FROM 
                SNOWFLAKE.ACCOUNT_USAGE.AUTOMATIC_CLUSTERING_HISTORY
            WHERE
                START_TIME >= DATEADD(month, -1, CURRENT_DATE())
            GROUP BY 
                TABLE_NAME, DATABASE_NAME, SCHEMA_NAME, CLUSTER_DATE
            ORDER BY 
                CLUSTER_DATE DESC;
            """
            return session.sql(query).to_pandas()

        def bytes_to_gb(bytes):
            return bytes / (1024 ** 3)

        clustering_data = fetch_clustering_metrics()

        if not clustering_data.empty:
            total_gb = bytes_to_gb(clustering_data['TOTAL_BYTES'].sum())
            total_ops = clustering_data['OPERATIONS_COUNT'].sum()
            top_table = clustering_data.groupby('TABLE_NAME')['TOTAL_BYTES'].sum().idxmax()

            st.markdown(
                f"""
                <style>
                .tables-container {{
                    display: flex;
                    justify-content: space-between;
                    padding: 32px 48px;
                    background: #f0faff;
                    font-family: 'Segoe UI', sans-serif;
                    border-radius: 16px;
                    margin-top: 24px;
                    box-shadow: 0 6px 16px rgba(0,0,0,0.06);
                }}

                .tables-text {{
                    max-width: 50%;
                    padding-right: 40px;
                }}

                .tables-title {{
                    font-size: 52px;
                    font-weight: 800;
                    line-height: 1.2;
                    background: linear-gradient(90deg, #2c80ff, #00d4ff);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    margin-bottom: 20px;
                }}

                .tables-description {{
                    font-size: 18px;
                    color: #1e293b;
                    line-height: 1.6;
                    max-width: 90%;
                    opacity: 0.9;
                }}

                .metrics-blocks {{
                    display: grid;
                    grid-template-columns: repeat(3, 1fr);
                    gap: 24px;
                    width: 45%;
                }}

                .metric-card {{
                    background: linear-gradient(135deg, #009efb, #00c6ff);
                    padding: 20px;
                    border-radius: 16px;
                    box-shadow: 0 4px 20px rgba(0, 191, 255, 0.3);
                    transition: transform 0.3s ease, box-shadow 0.3s ease;
                    cursor: pointer;
                    color: white;
                }}

                .metric-card:hover {{
                    transform: translateY(-5px);
                    box-shadow: 0 8px 24px rgba(0, 191, 255, 0.5);
                }}

                .metric-card h4 {{
                    font-size: 15px;
                    font-weight: 600;
                    margin: 0 0 6px 0;
                    text-transform: uppercase;
                    opacity: 0.85;
                }}

                .metric-card p {{
                    font-size: 24px;
                    font-weight: bold;
                    margin: 0;
                }}
                </style>

                <div class="tables-container">
                    <div class="tables-text">
                        <h1 class="tables-title">Top Tables by Reclustered Data</h1>
                        <p class="tables-description">
                            Analyze the top tables by data volume reclustered to uncover which tables are consuming the most resources and requiring the most frequent clustering. This helps in optimizing your storage and performance strategies.
                        </p>
                    </div>
                    <div class="metrics-blocks">
                        <div class="metric-card">
                            <h4>Total Data Reclustered</h4>
                            <p>{total_gb:.2f} GB</p>
                        </div>
                        <div class="metric-card">
                            <h4>Total Operations</h4>
                            <p>{total_ops:,}</p>
                        </div>
                        <div class="metric-card">
                            <h4>Most Active Table</h4>
                            <p>{top_table}</p>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Optional chart below the section
            with stylable_container(
                    key="reclustered-chart",
                    css_styles="""
                        {
                        background: #1A1D24;                     /* Match chart background color */
                        padding: 2rem;                           /* Adjusted padding for chart */
                        border-radius: 20px;                     /* Match chart corner radius */
                        width: 1300px;                            /* Slightly wider than chart width */
                        margin: 2rem auto;                       /* Centered with vertical spacing */
                        box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                                    0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                        border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                        overflow: hidden;                        /* Ensure chart stays within card */
                        position: relative;                     /* For potential overlay effects */
                        transition: all 0.3s ease;              /* Smooth transition for hover effect */
                        }
                        /* Hover effect */
                        .chart-card:hover {
                            transform: translateY(-5px);
                            box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                        0 12px 24px rgba(0,0,0,0.3);
                            transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                        }
                    """
            ):
                import altair as alt

                top_tables = clustering_data.groupby(['DATABASE_NAME', 'SCHEMA_NAME', 'TABLE_NAME'])['TOTAL_BYTES'].sum().nlargest(10).reset_index()
                top_tables['TOTAL_GB'] = top_tables['TOTAL_BYTES'].apply(bytes_to_gb)

                bar_chart = alt.Chart(top_tables).mark_bar().encode(
                    y=alt.Y('TABLE_NAME:N', sort='-x', title="Table Name"),
                    x=alt.X('TOTAL_GB:Q', title="Data Volume (GB)"),
                    color=alt.Color('DATABASE_NAME:N', legend=alt.Legend(title="Database")),
                    tooltip=['DATABASE_NAME', 'SCHEMA_NAME', 'TABLE_NAME', 'TOTAL_GB']
                ).properties(
                    height=400,
                    width=860,
                    title="Top 10 Tables by Reclustered Data Volume"
                ).configure(
                    background='transparent'  # Ensure chart background is transparent
                ).configure_title(
                    fontSize=16,
                    color='#ADD8E6',  # Light frosted blue for the title
                    anchor='middle'  # Center the title
                ).configure_axis(
                    titleFont='Segoe UI',
                    titleFontSize=14,
                    titleColor='#FFFFFF',  # White color for axis titles
                    labelFont='Segoe UI',
                    labelColor='#FFFFFF',  # White color for axis labels
                    domainColor='#555555',  # Light domain line color
                    gridColor='#2A2A2A',    # Light grid color for contrast
                    grid=True
                ).configure_legend(
                    labelFontSize=12,
                    labelColor='#FFFFFF',  # White for legend labels
                    titleFontSize=14,
                    titleColor='#ADD8E6'  # Light frosted blue for legend title
                ).configure_mark(
                    strokeWidth=2,
                    opacity=0.9
                )

                st.altair_chart(bar_chart, use_container_width=False)

            # Time Series Charts
            import streamlit as st
            import pandas as pd
            import altair as alt

            # Utility
            def bytes_to_gb(bytes):
                return bytes / (1024 ** 3)

            # Assume `clustering_data` is already fetched
            if not clustering_data.empty:
                clustering_data['TOTAL_GB'] = clustering_data['TOTAL_BYTES'].apply(bytes_to_gb)

                st.markdown("""
                    <style>
                    .dashboard-title {
                        font-size: 38px;
                        font-weight: 800;
                        color: #1f8ef1;
                        margin-top: 20px;
                        margin-bottom: 10px;
                    }
                    .section-title {
                        font-size: 26px;
                        font-weight: 700;
                        margin-top: 30px;
                        color: #0f172a;
                    }
                    .chart-box {
                        background: #f8fbff;
                        padding: 20px 25px;
                        margin-bottom: 30px;
                        border-radius: 15px;
                        box-shadow: 0 2px 12px rgba(0,0,0,0.05);
                    }
                    </style>
                """, unsafe_allow_html=True)

                st.markdown("<div class='dashboard-title'> Auto-Clustering Dashboard</div>", unsafe_allow_html=True)
                st.markdown("Visual overview of reclustering activity across databases and schemas for the last 30 days.")

                # Time Series and Top Tables Section

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("<h4 style='text-align:center;color:#00B4F0;'>Reclustering Activity Over Time</h4>",unsafe_allow_html=True)
                    time_chart = alt.Chart(clustering_data).mark_area(
                        interpolate='monotone', opacity=0.7
                    ).encode(
                        x=alt.X('CLUSTER_DATE:T', title="Date"),
                        y=alt.Y('sum(TOTAL_BYTES):Q', title="Reclustered Bytes"),
                        color=alt.Color('DATABASE_NAME:N', title="Database", scale=alt.Scale(scheme='dark2')),
                        tooltip=['CLUSTER_DATE', 'DATABASE_NAME', 'TABLE_NAME', 'TOTAL_BYTES']
                    ).properties(height=400)
                    st.altair_chart(time_chart, use_container_width=True)

                with col2:
                    st.markdown("<h4 style='text-align:center;color:#00B4F0;'>Top Tables By Reclustered Data</h4>",unsafe_allow_html=True)
                    top_tables = clustering_data.groupby(['DATABASE_NAME', 'SCHEMA_NAME', 'TABLE_NAME'])['TOTAL_BYTES'].sum().nlargest(10).reset_index()
                    top_tables['TOTAL_GB'] = top_tables['TOTAL_BYTES'].apply(bytes_to_gb)
                    bar_chart = alt.Chart(top_tables).mark_bar().encode(
                        y=alt.Y('TABLE_NAME:N', sort='-x', title="Table Name"),
                        x=alt.X('TOTAL_GB:Q', title="Data Volume (GB)"),
                        color=alt.Color('DATABASE_NAME:N', legend=alt.Legend(title="Database")),
                        tooltip=['DATABASE_NAME', 'SCHEMA_NAME', 'TABLE_NAME', 'TOTAL_GB']
                    ).properties(height=400)
                    st.altair_chart(bar_chart, use_container_width=True)

                # Spacer
                st.markdown("<br><br>", unsafe_allow_html=True)

                # Operations Breakdown Section
                st.markdown("<div class='dashboard-title'> Operations Breakdown</div>", unsafe_allow_html=True)

                col3, col4 = st.columns(2)

                with col3:
                    st.markdown("<h4 style='text-align:center;color:#00B4F0;'>Operation By Database</h4>",unsafe_allow_html=True)
                    db_ops = clustering_data.groupby('DATABASE_NAME')['OPERATIONS_COUNT'].sum()
                    st.bar_chart(db_ops)

                with col4:
                    st.markdown("<h4 style='text-align:center;color:#00B4F0;'>Operation By Schema</h4>",unsafe_allow_html=True)
                    schema_ops = clustering_data.groupby('SCHEMA_NAME')['OPERATIONS_COUNT'].sum().nlargest(10)
                    st.bar_chart(schema_ops)

            else:
                st.warning("No clustering activity detected in the last 30 days.")
        # Add analysis/recommendations
        with stylable_container(
            key="chart-card",
            css_styles="""
                {
                background: #ffffff;                     /* Match chart background color */
                padding: 2rem;                           /* Adjusted padding for chart */
                border-radius: 20px;                     /* Match chart corner radius */
                width: 700px;                            /* Slightly wider than chart width */
                margin: 2rem auto;                       /* Centered with vertical spacing */
                box-shadow: 0 8px 16px rgba(0,0,0,0.3), 
                            0 3px 9px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                overflow: hidden;                        /* Ensure chart stays within card */
                position: relative;                     /* For potential overlay effects */
                transition: all 0.3s ease;              /* Smooth transition for hover effect */
                }
                /* Hover effect */
                .chart-card:hover {
                    transform: translateY(-5px);
                    box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                0 12px 24px rgba(0,0,0,0.3);
                    transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                }
            """
        ):
            st.markdown("""
            **Recommendation Guide:**
            - Tables with >100GB reclustered weekly might need partitioning optimization
            - Databases with >50 daily operations could benefit from clustering key review
            - Consider merging small frequent operations into larger batches
            """)

    elif st.session_state.selected_tab == "Stage Analysis":
        if 'stages_data' not in st.session_state:
            st.session_state.stages_data = None
        if 'file_data' not in st.session_state:
            st.session_state.file_data = None
        if 'connection_params' not in st.session_state:
            st.session_state.connection_params = None

        # Sidebar for Snowflake connection
        with st.sidebar:
            st.title(" Snowflake Connection")
            
            with st.form("connection_form"):
                st.subheader("Enter Credentials")
                account = st.text_input("Account", placeholder="your-account.snowflakecomputing.com")
                user = st.text_input("Username")
                password = st.text_input("Password", type="password")
                warehouse = st.text_input("Warehouse", value="COMPUTE_WH")
                database = st.text_input("Database", value="")
                schema = st.text_input("Schema", value="")
                role = st.text_input("Role", value="")
                
                connect_button = st.form_submit_button("Connect to Snowflake")
                
            if connect_button:
                try:
                    connection_params = {
                        "account": "DASUHGF-EX21033",
                        "user": "tan",
                        "password": "WelcomeTA@2025",
                        "role": "ACCOUNTADMIN",
                        "warehouse": "COMPUTE_WH",
                        "database": "MY_DATABASE",
                        "schema": "MY_SCHEMA"
                    }
                            # Test connection
                    conn = snowflake.connector.connect(**connection_params)
                    conn.close()
            
                    st.session_state.connection_params = connection_params
                    st.success("Connection successful!")
                    
                    # Clear previous data
                    st.session_state.stages_data = None
                    st.session_state.file_data = None
                    
                except Exception as e:
                    st.error(f"Connection failed: {str(e)}")

        # Main app
        st.title(" Snowflake Stage Analyzer")
        st.markdown("Analyze all stages in your Snowflake account to understand storage usage and file distributions.")

        if st.session_state.connection_params:
            # Button to fetch stage data
            if st.button("Analyze Stages", disabled=not st.session_state.connection_params):
                with st.spinner("Analyzing stages across your Snowflake account..."):
                    try:
                        # Connect to Snowflake
                        conn = snowflake.connector.connect(**st.session_state.connection_params)
                        cursor = conn.cursor()
                        
                        # Query to get all stages across all schemas in all databases
                        cursor.execute("""
                        SELECT 
                            stage_catalog as database,
                            stage_schema as schema,
                            stage_name as name,
                            CASE 
                                WHEN stage_type = 'INTERNAL' THEN 'INTERNAL'
                                ELSE 'EXTERNAL'
                            END as stage_type
                        FROM 
                            information_schema.stages
                        ORDER BY 
                            database, schema, name
                        """)
                        
                        # Get all stages
                        stages = cursor.fetchall()
                        total_stages = len(stages)
                        
                        if total_stages == 0:
                            st.warning("No stages found in your Snowflake account.")
                        else:
                            # Create stages DataFrame
                            stages_df = pd.DataFrame(stages, columns=['database', 'schema', 'name', 'type'])
                            stages_df['full_name'] = stages_df['database'] + '.' + stages_df['schema'] + '.' + stages_df['name']
                            
                            # Prepare to collect file information
                            file_data = []
                            
                            # Query each stage for file information
                            progress_bar = st.progress(0)
                            for i, row in enumerate(stages_df.iterrows()):
                                _, row = row
                                db = row['database']
                                schema = row['schema']
                                stage = row['name']
                                full_stage_name = f"{db}.{schema}.{stage}"
                                
                                try:
                                    # List files in the stage
                                    cursor.execute(f"LIST @\"{db}\".\"{schema}\".\"{stage}\"")
                                    files = cursor.fetchall()
                                    
                                    # Count file extensions
                                    ext_counts = defaultdict(int)
                                    for file in files:
                                        file_path = file[0]
                                        if '.' in file_path:
                                            ext = file_path.split('.')[-1].lower()
                                            ext_counts[ext] += 1
                                        else:
                                            ext_counts['no_extension'] += 1
                                    
                                    # Add to file data
                                    for ext, count in ext_counts.items():
                                        file_data.append({
                                            'stage_full_name': full_stage_name,
                                            'database': db,
                                            'schema': schema,
                                            'stage_name': stage,
                                            'stage_type': row['type'],
                                            'file_type': ext,
                                            'file_count': count
                                        })
                                        
                                except Exception as e:
                                    st.warning(f"Could not access stage {full_stage_name}: {str(e)}")
                                    continue
                                
                                progress_bar.progress((i + 1) / len(stages_df))
                            
                            # Create file types DataFrame
                            file_types_df = pd.DataFrame(file_data)
                            
                            # Store in session state
                            st.session_state.stages_data = stages_df
                            st.session_state.file_data = file_types_df
                            st.success(f"Analysis complete! Found {total_stages} stages.")
                            
                    except Exception as e:
                        st.error(f"Error in stage analysis: {str(e)}")
                    finally:
                        if 'cursor' in locals():
                            cursor.close()
                        if 'conn' in locals():
                            conn.close()

            # Display results if available
            if st.session_state.stages_data is not None and st.session_state.file_data is not None:
                stages_df = st.session_state.stages_data
                file_types_df = st.session_state.file_data
                
                # Metrics row
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Stages", len(stages_df))
                with col2:
                    internal_stages = len(stages_df[stages_df['type'] == 'INTERNAL'])
                    st.metric("Internal Stages", internal_stages)
                with col3:
                    external_stages = len(stages_df[stages_df['type'] == 'EXTERNAL'])
                    st.metric("External Stages", external_stages)
                
                # Stage overview
                st.subheader("Stage Overview")
                st.dataframe(stages_df[['full_name', 'type']].rename(columns={
                    'full_name': 'Stage',
                    'type': 'Type'
                }), hide_index=True, use_container_width=True)
                
                # File type analysis
                st.subheader("File Type Distribution")
                
                # Aggregate file counts
                file_counts = file_types_df.groupby(['stage_full_name', 'file_type'])['file_count'].sum().unstack().fillna(0)
                file_counts['Total Files'] = file_counts.sum(axis=1)
                file_counts = file_counts.sort_values('Total Files', ascending=False)
                
                # Display file counts table
                st.dataframe(file_counts, use_container_width=True)
                
                # Visualizations
                col1, col2 = st.columns(2)
                
                with col1:
                    # Stage type distribution
                    fig = px.pie(
                        stages_df,
                        names='type',
                        title='Stage Type Distribution',
                        hole=0.4
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Top file types
                    top_file_types = file_types_df.groupby('file_type')['file_count'].sum().nlargest(10)
                    fig = px.bar(
                        top_file_types,
                        title='Top 10 File Types Across All Stages',
                        labels={'value': 'File Count', 'index': 'File Type'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                # Detailed view by stage
                st.subheader("Detailed Stage Analysis")
                selected_stage = st.selectbox(
                    "Select a stage to view details",
                    options=file_types_df['stage_full_name'].unique()
                )
                
                stage_details = file_types_df[file_types_df['stage_full_name'] == selected_stage]
                
                if not stage_details.empty:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"""
                        **Stage Information**
                        - **Database:** {stage_details.iloc[0]['database']}
                        - **Schema:** {stage_details.iloc[0]['schema']}
                        - **Name:** {stage_details.iloc[0]['stage_name']}
                        - **Type:** {stage_details.iloc[0]['stage_type']}
                        """)
                        
                    with col2:
                        total_files = stage_details['file_count'].sum()
                        st.metric("Total Files in Stage", total_files)
                        
                        # Display file type badges
                        st.markdown("**File Types Present:**")
                        for _, row in stage_details.iterrows():
                            st.markdown(f"""
                            <div class="file-type-badge" style='color:white;'>
                                {row['file_type']}: {row['file_count']}
                            </div>
                            """, unsafe_allow_html=True)
                    
                    # File type distribution for selected stage
                    fig = px.pie(
                        stage_details,
                        names='file_type',
                        values='file_count',
                        title=f'File Type Distribution in {selected_stage}'
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
        else:
            st.info("Please connect to Snowflake using the sidebar to begin stage analysis.")
        st.markdown("---")
        st.markdown("""
        <style>
            .footer {
                font-size: 12px;
                color: #6c757d;
                text-align: center;
            }
        </style>
        <div class="footer">
            Snowflake Stage Analyzer • Part of Cost Optimizer App
        </div>
        """, unsafe_allow_html=True)

       ############################# 
 
    if st.session_state.selected_tab == "Snowpipe":
        st.markdown(
            f"""
            <style>
            .workflow-container {{ 
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}

            .heading-description {{
                font-size: 18px;
                color: #B2BEB5;
                line-height: 1.5;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.9;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Snowpipe Cost Details
                    </h1>
                    <p class="heading-description">
                        Shows the real time Snowpipe Cost details over the last 30 days and Real-time Snowpipe data ingestion costs
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        df = fetch_snowpipe_data()
        total_bytes = df["TOTAL_BYTES"].iloc[0] or 0
        total_credits = df["TOTAL_CREDITS"].iloc[0] or 0
        total_files = df["TOTAL_FILES"].iloc[0] or 0

    # Define messages
        credits_message = f"Total Credits Consumed: {total_credits}" if total_credits > 0 else "No credits Consumed by Snowpipes in last 30 days!"
        files_message = f"Total Files Ingested: {total_files}" if total_files > 0 else "No files ingested in last 30 days!"
        #recommendation_message = "Monitor Snowpipe usage to optimize costs." if total_files > 0 else "No recommendations!"
    
        # Create three columns
        col1, col2 = st.columns(2)
    
        col1.info(credits_message)
        col2.info(files_message)
        #col3.info(files_message)  # Repeated for UI alignment
    
        
#------------ DATA lineage ------------------------------------

        query = """
        SELECT 
            DEPENDENCY_TYPE,
            REFERENCED_DATABASE,
            REFERENCED_OBJECT_DOMAIN,
            REFERENCED_OBJECT_NAME,
            REFERENCED_SCHEMA,
            REFERENCING_DATABASE,
            REFERENCING_OBJECT_DOMAIN,
            REFERENCING_OBJECT_NAME,
            REFERENCING_SCHEMA
        FROM SNOWFLAKE.ACCOUNT_USAGE.OBJECT_DEPENDENCIES
        WHERE REFERENCING_DATABASE  NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA') AND
        REFERENCED_DATABASE  NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
        ORDER BY REFERENCING_OBJECT_NAME;
        """
        
        df = session.sql(query).to_pandas()  # Convert to Pandas DataFrame
       
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}

            .heading-description {{
                font-size: 18px;
                color: #B2BEB5;
                line-height: 1.5;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.9;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Data Lineage and Impact Analysis
                    </h1>
                    <p class="heading-description">
                        Trace data flow across tables and Snowpipes
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # **Use `st.data_editor()` for an interactive table**
        st.data_editor(
            df,
            use_container_width=True,
            num_rows="dynamic",
            height=400
        )
        
        # **Download Button**
        st.download_button(
            label="Download as CSV",
            data=df.to_csv(index= True),
            file_name="data_lineage.csv",
            mime="text/csv"
        )

    elif st.session_state.selected_tab == "Storage":
       # Get base64 string of the icon
        icon_base64 = image_to_base64("images/tasks.png")

        # Set custom layout using HTML + CSS
        st.markdown(
        f"""
        <style>
        .workflow-container {{
            display: flex;
            justify-content: space-between;
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
            align-items: center;
        }}

        .workflow-text {{
            max-width: 40%;
            padding-right: 40px;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}

        .workflow-features {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
            width: 60%;
        }}

        .feature-block {{
            background: white;
            padding: 16px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,110,255,0.06);
            min-height: 180px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            cursor: pointer;
        }}

        .feature-block:hover {{
            transform: translateY(-5px);
            box-shadow: 0 6px 20px rgba(0,110,255,0.15);
        }}  

        .feature-block img {{
            width: 48px;
            height: 48px;
            margin-bottom: 2px;
        }}

        .feature-block h4 {{
            font-size: 16px;
            font-weight: 700;
            color: #2e2e38;
            margin: 0 0 4px 0;
        }}

        .feature-block p {{
            font-size: 14px;
            color: #666;
            line-height: 1.4;
            margin: 0;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Snowflake Task Monitoring
                </h1>
                <p class="heading-description">
                    Track and monitor your Snowflake task executions with detailed logs and history.
                </p>
            </div>
            <div class="workflow-features">
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                    <h4>Execution History</h4>
                    <p>View a dataframe of all recent task runs with their statuses and timestamps.</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Views Icon">
                    <h4>Error Logs</h4>
                    <p>Analyze a dataframe of failed task executions with detailed error messages.</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Automation Icon">
                    <h4>Task Insights</h4>
                    <p>Gain insights into recurring issues or trends across your automated tasks.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
        )

        st.write("**Storage cost analysis for optimized data management**.")
        st.divider()
        df = fetch_storage_data()
        df["USAGE_DATE"] = pd.to_datetime(df["USAGE_DATE"])
        df = df.sort_values(by="USAGE_DATE", ascending=False)
        #st.subheader("Snowflake Cost Analysis (Last 30 Days)")
        
        with stylable_container(
                    key="chart-card",
                    css_styles="""
                        {
                        background: #1A1D24;                     /* Match chart background color */
                        padding: 2rem;                           /* Adjusted padding for chart */
                        border-radius: 20px;                     /* Match chart corner radius */
                        width: 1300px;                            /* Slightly wider than chart width */
                        margin: 2rem auto;                       /* Centered with vertical spacing */
                        box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                                    0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                        border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                        overflow: hidden;                        /* Ensure chart stays within card */
                        position: relative;                     /* For potential overlay effects */
                        transition: all 0.3s ease;              /* Smooth transition for hover effect */
                        }
                        /* Hover effect */
                        .chart-card:hover {
                            transform: translateY(-5px);
                            box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                        0 12px 24px rgba(0,0,0,0.3);
                            transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                        }
                    """
        ):
        
            import plotly.express as px

            # Format numbers as human-readable text (e.g., 1.2k, 3.5M)
            def human_format(num):
                if abs(num) >= 1_000_000:
                    return f"{num/1_000_000:.1f}M"
                elif abs(num) >= 1_000:
                    return f"{num/1_000:.1f}k"
                else:
                    return str(round(num))

            # Add formatted text labels to DataFrame
            df["LABELS"] = df["AVERAGE_BYTES"].apply(human_format)

            # Create the line chart
            perf_chart = px.line(
                df,
                x="USAGE_DATE",
                y="AVERAGE_BYTES",
                color="ACCOUNT_NAME",
                title="Storage Usage Over Time",
                labels={"AVERAGE_BYTES": "Avg Bytes Used"},
            )

            # Update chart to include markers and white value labels
            perf_chart.update_traces(
                mode="lines+markers+text",
                text=df["LABELS"],
                textposition="top center",
                textfont=dict(
                    family="Segoe UI",
                    size=11,
                    color="white"
                ),
                marker=dict(size=6)
            )

            # Apply layout styling and Y-axis formatting
            perf_chart.update_layout(
                plot_bgcolor='rgba(0, 0, 0, 0)',
                paper_bgcolor='rgba(0, 0, 0, 0)',
                title_font=dict(size=18, color='#ADD8E6', family='Segoe UI'),
                title_x=0.5,
                xaxis=dict(
                    title_font=dict(size=14, color='#FFFFFF'),
                    tickfont=dict(color='#FFFFFF')
                ),
                yaxis=dict(
                    title_font=dict(size=14, color='#FFFFFF'),
                    tickfont=dict(color='#FFFFFF'),
                    tickformat=".2s"  # Abbreviated y-axis ticks (e.g., 1k, 1M)
                ),
                legend=dict(
                    title_font=dict(size=14, color='#ADD8E6'),
                    font=dict(size=12, color='#FFFFFF')
                )
            )

            # Render in Streamlit
            st.plotly_chart(perf_chart, use_container_width=False)
            st.divider()

    #----------------------------------------------
        query = """
                SELECT 
                DATABASE_NAME, 
                AVERAGE_DATABASE_BYTES 
            FROM SNOWFLAKE.ORGANIZATION_USAGE.DATABASE_STORAGE_USAGE_HISTORY
            WHERE DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
            ORDER BY AVERAGE_DATABASE_BYTES DESC;

                """

# Fetch data from Snowflake
        df = session.sql(query).to_pandas()
        
        # Convert bytes to GB for better readability
        df["STORAGE_GB"] = df["AVERAGE_DATABASE_BYTES"] / (1024**3)
        
        # Streamlit Title
        # Get base64 string of the icon
        icon_base64 = image_to_base64("images/tasks.png")

        # Set custom layout using HTML + CSS
        st.markdown(
        f"""
        <style>
        .workflow-container {{
            display: flex;
            justify-content: space-between;
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
            align-items: center;
        }}

        .workflow-text {{
            max-width: 40%;
            padding-right: 40px;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}

        .workflow-features {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
            width: 60%;
        }}

        .feature-block {{
            background: white;
            padding: 16px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,110,255,0.06);
            min-height: 180px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            cursor: pointer;
        }}

        .feature-block:hover {{
            transform: translateY(-5px);
            box-shadow: 0 6px 20px rgba(0,110,255,0.15);
        }}  

        .feature-block img {{
            width: 48px;
            height: 48px;
            margin-bottom: 2px;
        }}

        .feature-block h4 {{
            font-size: 16px;
            font-weight: 700;
            color: #2e2e38;
            margin: 0 0 4px 0;
        }}

        .feature-block p {{
            font-size: 14px;
            color: #666;
            line-height: 1.4;
            margin: 0;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Database Storage Usage Analysis
                </h1>
                <p class="heading-description">
                    Explore and evaluate storage usage (in GB) across different Snowflake databases to manage cost and capacity effectively.
                </p>
            </div>
            <div class="workflow-features">
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Storage Icon">
                    <h4>Database Size</h4>
                    <p>Visualize GBs consumed by each database</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Growth Icon">
                    <h4>Growth Patterns</h4>
                    <p>Track usage growth over time to forecast storage needs</p>
                </div>
                <div class="feature-block">
                    <img src="data:image/png;base64,{icon_base64}" alt="Efficiency Icon">
                    <h4>Efficiency Checks</h4>
                    <p>Identify underutilized or oversized databases</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
        )

        with stylable_container(
                    key="database-storage-analysis",
                    css_styles="""
                        {
                        background: #1A1D24;                     /* Match chart background color */
                        padding: 2rem;                           /* Adjusted padding for chart */
                        border-radius: 20px;                     /* Match chart corner radius */
                        width: 920px;                            /* Slightly wider than chart width */
                        margin: 2rem auto;                       /* Centered with vertical spacing */
                        box-shadow: 0 16px 32px rgba(0,0,0,0.3), 
                                    0 6px 18px rgba(0,0,0,0.25); /* Enhanced layered shadow */
                        border: 1px solid rgba(255,255,255,0.1); /* Subtle border for depth */
                        overflow: hidden;                        /* Ensure chart stays within card */
                        position: relative;                     /* For potential overlay effects */
                        transition: all 0.3s ease;              /* Smooth transition for hover effect */
                        }
                        /* Hover effect */
                        .chart-card:hover {
                            transform: translateY(-5px);
                            box-shadow: 0 24px 48px rgba(0,0,0,0.4), 
                                        0 12px 24px rgba(0,0,0,0.3);
                            transition: transform 0.3s ease, box-shadow 0.3s ease;  /* Smooth transition */

                        }
                    """
        ): 
            # Bar chart using Altair
            
            chart = (
                alt.Chart(df)
                .mark_arc(innerRadius=50)  # Creating a donut (pie) chart with innerRadius
                .encode(
                    theta=alt.Theta("STORAGE_GB:Q", title="Storage Usage (GB)"),  # Data for the pie slices
                    color=alt.Color("DATABASE_NAME:N", legend=alt.Legend(title="Database Name")),  # Color by Database
                    tooltip=["DATABASE_NAME", "STORAGE_GB"]  # Tooltip for each slice
                )
                .properties(width=800, height=400, title="Storage Usage by Database")
                .configure(
                    background='transparent'  # Transparent background
                )
                .configure_title(
                    fontSize=18,
                    color='#ADD8E6',  # Light frosted blue title
                    anchor='middle'
                )
                .configure_legend(
                    titleFontSize=14,
                    labelFontSize=12,
                    titleColor='#ADD8E6',  # Light frosted blue legend title
                    labelColor='#FFFFFF'  # White legend labels
                )
                .configure_axis(
                    titleFontSize=14,
                    labelFontSize=12,
                    titleColor='#FFFFFF',  # White axis titles
                    labelColor='#FFFFFF'  # White axis labels
                )
            )

            st.altair_chart(chart, use_container_width=False)

#--------- unsued tables ---------------------------------------


       
        def fetch_storage_metrics():
            query = """
            SELECT 
                TABLE_NAME,
                TABLE_CATALOG AS DATABASE_NAME,
                ACTIVE_BYTES,
                FAILSAFE_BYTES,
                TIME_TRAVEL_BYTES,
                DELETED,
                IS_TRANSIENT,
                TABLE_CREATED,
                TABLE_DROPPED
            FROM SNOWFLAKE.ACCOUNT_USAGE.TABLE_STORAGE_METRICS
            WHERE DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')
            ORDER BY TABLE_CREATED DESC;
            """
            return session.sql(query).to_pandas()
        
        # Fetch Data
        df_storage = fetch_storage_metrics()
        

        st.markdown(
            f"""
            <style>
            .workflow-container {{
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}

            .heading-description {{
                font-size: 18px;
                color: #2e2e38;
                line-height: 1.5;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.9;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Table Storage Insights
                    </h1>
                    <p class="heading-description">
                        Analyze table storage usage and uncover insights into FailSafe storage, Time Travel bytes, and retention policies.
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
                
        # ** Unused Tables Section**
        with st.expander(" View Unused Tables", expanded=True):
            unused_df = df_storage[(df_storage["ACTIVE_BYTES"] == 0) | (df_storage["DELETED"] == True)]
            if not unused_df.empty:
                st.dataframe(unused_df, use_container_width=True)
            else:
                st.success("No unused tables detected! 🎉")
        
        # ** FailSafe Storage Section**
        with st.expander(" View FailSafe Storage", expanded=False):
            st.subheader(" Tables Using FailSafe Storage")
            failsafe_df = df_storage[df_storage["FAILSAFE_BYTES"] > 0]
            if not failsafe_df.empty:
                st.dataframe(failsafe_df, use_container_width=True)
            else:
                st.success("No tables using FailSafe storage! 🚀")
        
        # **Retention Policies Section**
        with st.expander(" View Retention Policies", expanded=False):
            st.subheader(" Time Travel & Retention Insights")
            retention_df = df_storage[df_storage["TIME_TRAVEL_BYTES"] > 0]
            if not retention_df.empty:
                st.dataframe(retention_df, use_container_width=True)
            else:
                st.info("No significant retention policies found.")
        
        st.info("Optimize storage by dropping unused tables and reviewing retention policies!")
        

        #-------------- TABLE WASTAGE -------------------------------------
        df_storage = check_storage_wastage()
    
        # Check for Permanent Table Wastage
        permanent_wastage = df_storage[df_storage["TABLE_TYPE"] == "PERMANENT"]["WASTED_STORAGE"].sum()
        transient_wastage = df_storage[df_storage["TABLE_TYPE"] == "TRANSIENT"]["WASTED_STORAGE"].sum()
        #st.subheader("Storage Optimization")
        col1, col2 = st.columns(2)
    
        with col1:
            if permanent_wastage == 0:
                st.info("✅ No wastage of storage on permanent tables identified!")
            else:
                st.warning(f"⚠️ Wastage on permanent tables: {permanent_wastage / 1024**3:.2f} GB")

        with col2:
            if transient_wastage == 0:
                st.info("✅ No wastage of storage on transient tables identified!")
            else:
                st.warning(f"⚠️ Wastage on transient tables: {transient_wastage / 1024**3:.2f} GB")   

    elif st.session_state.selected_tab == "Task":
        def fetch_snowflake_tasks():
            query = """
            SELECT 
                NAME AS TASK_NAME, 
                DATABASE_NAME, 
                SCHEMA_NAME, 
                STATE, 
                SCHEDULED_TIME, 
                QUERY_START_TIME, 
                COMPLETED_TIME, 
                ERROR_MESSAGE 
            FROM SNOWFLAKE.ACCOUNT_USAGE.TASK_HISTORY
            WHERE DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA','COST_OPTIMIZER_FOR_SNOWFLAKE')
            ORDER BY COMPLETED_TIME DESC
            LIMIT 100;
            """
            return session.sql(query).to_pandas()
        
        icon_base64 = image_to_base64("images/tasks.png")

        # Set custom layout using HTML + CSS
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                display: flex;
                justify-content: space-between;
                align-items: flex-start;
                padding: 40px;
                background-color: #fef4ff; /* Light pastel background */
                font-family: Arial, sans-serif;
            }}

            .workflow-text {{
                max-width: 40%;
            }}

            .snowflake-title {{
                font-size: 60px;
                font-weight: 1200;
                line-height: 1.2;
                margin-bottom: 12px;
                font-family: 'Segoe UI', sans-serif;
            }}

            .snowflake-title .blue {{
                color: #00bfff;  /* Snowflake blue */
            }}

            .snowflake-title .dark {{
                color: #2e2e38;  /* Deep charcoal */
            }}

            .workflow-text p {{
                font-size: 18px;
                color: #444;
            }}

            .workflow-features {{
                display: flex;
                gap: 60px;
            }}

            .feature-block {{
                text-align: left;
                max-width: 180px;
            }}

            .feature-block img {{
                width: 48px;
                height: 48px;
                margin-bottom: 16px;
            }}

            .feature-block h4 {{
                font-size: 16px;
                font-weight: bold;
                margin-bottom: 6px;
            }}

            .feature-block p {{
                font-size: 14px;
                color: #555;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        <span class="blue">Snowflake</span><br>
                        <span class="dark">Task Monitoring.</span>
                    </h1>
                    <p>Track and monitor your Snowflake task executions with detailed logs and history.</p>
                </div>
                <div class="workflow-features">
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Tasks Icon">
                        <h4>Execution History</h4>
                        <p>View a dataframe of all recent task runs with their statuses and timestamps.</p>
                    </div>
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Views Icon">
                        <h4>Error Logs</h4>
                        <p>Analyze a dataframe of failed task executions with detailed error messages.</p>
                    </div>
                    <div class="feature-block">
                        <img src="data:image/png;base64,{icon_base64}" alt="Automation Icon">
                        <h4>Task Insights</h4>
                        <p>Gain insights into recurring issues or trends across your automated tasks.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        # Fetch task history
        df_tasks = fetch_snowflake_tasks()
        
        # **Tab Layout**
        tab1, tab2 = st.tabs(["Task Execution History", " Error Logs"])
        
        # **Task Monitoring**
        with tab1:
            st.subheader("Task Execution History")
            if not df_tasks.empty:
                st.dataframe(df_tasks, use_container_width=True)
            else:
                st.warning("No task history available.")
        
        # **Error Logs**
        with tab2:
            st.subheader("Task Failures")
            df_errors = df_tasks[df_tasks["STATE"] == "FAILED"]
            if not df_errors.empty:
                st.dataframe(df_errors, use_container_width=True)
            else:
                st.success("No failed tasks found! ")

    elif st.session_state.selected_tab == "Custom Alerts":
        def fetch_alerts_data():
            query = """
            SELECT 
                QUERY_ID,
                USER_NAME,
                WAREHOUSE_NAME,
                EXECUTION_TIME,
                TOTAL_ELAPSED_TIME,
                CREDITS_USED_CLOUD_SERVICES,
                ERROR_MESSAGE
            FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
            WHERE (TOTAL_ELAPSED_TIME > 60000 -- Long-running queries (1 min)
               OR ERROR_MESSAGE IS NOT NULL)  -- Failed queries
                 AND DATABASE_NAME NOT IN ('SNOWFLAKE', 'INFORMATION_SCHEMA')

            ORDER BY TOTAL_ELAPSED_TIME DESC
            LIMIT 50;
            """
            return session.sql(query).to_pandas()
        
        # Fetch Data
        df_alerts = fetch_alerts_data()
        
        st.markdown(
            f"""
            <style>
            .workflow-container {{
                padding: 32px 48px;
                background: #f8f9ff;
                font-family: 'Inter', sans-serif;
                margin: 24px 0;
            }}

            .workflow-text {{
                max-width: 100%;
            }}

            .snowflake-title {{
                font-size: 56px;
                font-weight: 800;
                line-height: 1;
                margin: 0 0 16px 0;
                letter-spacing: -1.2px;
                background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}

            .heading-description {{
                font-size: 18px;
                color: #2e2e38;
                line-height: 1.5;
                margin-bottom: 24px;
                max-width: 90%;
                opacity: 0.9;
            }}
            </style>

            <div class="workflow-container">
                <div class="workflow-text">
                    <h1 class="snowflake-title">
                        Monitor high-cost queries, failed tasks & security breaches
                    </h1>
                    <p class="heading-description">
                        Stay on top of resource-draining queries, track failed task executions, and identify security breaches across your Snowflake environment.
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
                
        # **High-Cost Queries Alert**
        with st.expander(" View High-Cost Queries", expanded=True):
            high_cost_df = df_alerts[df_alerts["CREDITS_USED_CLOUD_SERVICES"] > 10]  # Customize threshold
            if not high_cost_df.empty:
                st.dataframe(high_cost_df, use_container_width=True)
                st.warning("⚠️ Consider optimizing these expensive queries!")
            else:
                st.success("No high-cost queries detected. 🎉")
        
        # ** Failed Queries Alert**
        with st.expander(" View Failed Queries", expanded=False):
            failed_df = df_alerts[df_alerts["ERROR_MESSAGE"].notna()]
            if not failed_df.empty:
                st.dataframe(failed_df, use_container_width=True)
                st.error("Investigate failed queries & fix issues!")
            else:
                st.success("No failed queries detected. ✅")
        st.divider()
        def create_snowflake_task(task_name, sql_statement, schedule):
            try:
                task_identifier = task_name.replace(" ", "_").upper()  # Format task name for Snowflake
                create_task_query = f"""
                CREATE OR REPLACE TASK {task_identifier}
                WAREHOUSE = MY_WAREHOUSE
                SCHEDULE = '{schedule}'
                AS {sql_statement}
                """
                session.sql(create_task_query).collect()
                return f"✅ Task '{task_name}' has been scheduled successfully!"
            except Exception as e:
                return f"❌ Error: {str(e)}"
        
        # -------------------------------------
        # 🔍 Function to Fetch Task History
        # -------------------------------------
        def fetch_task_history():
            query = """
            SELECT NAME, STATE, SCHEDULED_TIME, COMPLETED_TIME, ERROR_MESSAGE
            FROM SNOWFLAKE.ACCOUNT_USAGE.TASK_HISTORY
            WHERE NAME IN ('CLEAN_OLD_TABLES', 'REBUILD_MATERIALIZED_VIEWS', 'OPTIMIZE_WAREHOUSES')
            ORDER BY SCHEDULED_TIME DESC
            LIMIT 50
            """
            return session.sql(query).to_pandas()
        
 
elif selected_page == "Manage Access":

    icon_base64 = image_to_base64("images/tasks.png")

    # Set custom layout using HTML + CSS
    st.markdown(
    f"""
    <style>
    .workflow-container {{
        display: flex;
        justify-content: space-between;
        padding: 32px 48px;
        background: #f8f9ff;
        font-family: 'Inter', sans-serif;
        margin: 24px 0;
        align-items: center;
    }}

    .workflow-text {{
        max-width: 40%;
        padding-right: 40px;
    }}

    .snowflake-title {{
        font-size: 56px;
        font-weight: 800;
        line-height: 1;
        margin: 0 0 16px 0;
        letter-spacing: -1.2px;
        background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .heading-description {{
        font-size: 18px;
        color: #2e2e38;
        line-height: 1.5;
        margin-bottom: 24px;
        max-width: 90%;
        opacity: 0.9;
    }}

    .workflow-features {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 24px;
        width: 60%;
    }}

    .feature-block {{
        background: white;
        padding: 16px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,110,255,0.06);
        min-height: 180px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        cursor: pointer;
    }}

    .feature-block:hover {{
    transform: translateY(-5px);
    box-shadow: 0 6px 20px rgba(0,110,255,0.15);
    }}  

    .feature-block img {{
        width: 48px;
        height: 48px;
        margin-bottom: 2px;
    }}

    .feature-block h4 {{
        font-size: 16px;
        font-weight: 700;
        color: #2e2e38;
        margin: 0 0 4px 0;
    }}

    .feature-block p {{
        font-size: 14px;
        color: #666;
        line-height: 1.4;
        margin: 0;
    }}
    </style>

    <div class="workflow-container">
        <div class="workflow-text">
            <h1 class="snowflake-title">
                Snowflake User Management Console 
            </h1>
            <p class="heading-description">
                Manage users and roles with ease
            </p>
        </div>
        <div class="workflow-features">
            <div class="feature-block">
                <img src="data:image/png;base64,{icon_base64}" alt="User Icon">
                <h4>Create Users</h4>
                <p>Easily create and manage Snowflake users with custom access controls</p>
            </div>
            <div class="feature-block">
                <img src="data:image/png;base64,{icon_base64}" alt="Role Icon">
                <h4>Create Roles</h4>
                <p>Define roles with specific privileges and assign them to users programmatically</p>
            </div>
            <div class="feature-block">
                <img src="data:image/png;base64,{icon_base64}" alt="Sync Icon">
                <h4>Live Snowflake Sync</h4>
                <p>All changes instantly reflect in your Snowflake account in real-time</p>
            </div>
        </div>

    </div>
    """,
    unsafe_allow_html=True
)
    @st.fragment
    def user_management_fragment():
        with stylable_container(
            key="user-card-enhanced",
            css_styles="""
                {
                    background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                    backdrop-filter: blur(10px);
                    padding: 3rem;
                    border-radius: 20px;
                    max-width: 940px;
                    margin: 3rem auto;  
                    box-shadow: 0 12px 30px rgba(0,0,0,0.08);
                    border: 1px solid #e6e6e6;
                    font-family: 'Segoe UI', sans-serif;
                    box-shadow: 0 8px 32px rgba(41, 132, 210, 0.1);
                }
            """
        ):
            def get_roles():
                try:
                    roles_result = session.sql("SHOW ROLES").collect()
                    return [{"ROLE_NAME": row["name"]} for row in roles_result]
                except Exception as e:
                    print(f"Error fetching roles: {e}")
                    return []
        
            def get_available_privileges(object_type):
                """Returns privileges based on object type with hierarchical relationships"""
                privilege_map = {
                    "ACCOUNT": ["CREATE DATABASE", "CREATE USER", "CREATE ROLE", "CREATE WAREHOUSE"],
                    "WAREHOUSE": ["USAGE", "OPERATE", "MODIFY", "MONITOR"],
                    "DATABASE": ["USAGE", "CREATE SCHEMA", "MODIFY", "MONITOR"],
                    "SCHEMA": ["USAGE", "CREATE TABLE", "CREATE VIEW", "CREATE FUNCTION", 
                            "CREATE PROCEDURE", "MODIFY", "MONITOR"],
                    "TABLE": ["SELECT", "INSERT", "UPDATE", "DELETE", "TRUNCATE", "REFERENCES"],
                    "VIEW": ["SELECT"],
                    "FUNCTION": ["USAGE"],
                    "PROCEDURE": ["USAGE"],
                    "STAGE": ["USAGE", "READ", "WRITE"]
                }
                return privilege_map.get(object_type, [])

            def get_snowflake_objects(object_type, parent_path=""):
                """Fetch available objects of specified type from Snowflake"""
                try:
                    if object_type == "DATABASE":
                        result = session.sql("SHOW DATABASES").collect()
                        return [row["name"] for row in result]
                    elif object_type == "SCHEMA":
                        if not parent_path:
                            return []
                        result = session.sql(f"SHOW SCHEMAS IN DATABASE {parent_path}").collect()
                        return [row["name"] for row in result]
                    elif object_type == "TABLE":
                        if not parent_path:
                            return []
                        result = session.sql(f"SHOW TABLES IN SCHEMA {parent_path}").collect()
                        return [row["name"] for row in result]
                    elif object_type == "VIEW":
                        if not parent_path:
                            return []
                        result = session.sql(f"SHOW VIEWS IN SCHEMA {parent_path}").collect()
                        return [row["name"] for row in result]
                    elif object_type == "WAREHOUSE":
                        result = session.sql("SHOW WAREHOUSES").collect()
                        return [row["name"] for row in result]
                    return []
                except Exception as e:
                    st.error(f"Error fetching {object_type} objects: {str(e)}")
                    return []
                
            tab1, tab2, tab3 = st.tabs(["Create User", "Create Role","Assign Privileges"])

            with tab1:
                st.markdown("<h3 style='color:#ffffff; font-weight:bold; text-align:center;'>Create New User</h3>",unsafe_allow_html=True)
                with st.form("create_user_form"):
                    cols = st.columns(2)
                    
                    with cols[0]:
                        username = st.text_input("Username*")
                        email = st.text_input("Email*")
                        password = st.text_input("Password*", type="password")
                    
                    with cols[1]:
                        # Get fresh roles list
                        roles = get_roles()
                        role_options = [row['ROLE_NAME'] for row in roles] if roles else []
                        assigned_role = st.selectbox("Assign Role*", options=role_options)
                        
                        warehouse = st.selectbox(
                            "Default Warehouse*",
                            options=['COMPUTE_WH', 'REPORTING_WH', 'ETL_WH']
                        )
                    
                    # Proper form submit button
                    if st.form_submit_button("Create User"):
                        if not all([username, email, password, assigned_role, warehouse]):
                            st.warning("⚠️ Please fill all required fields")
                        else:
                            try:
                                # Step 1: Create the user
                                create_user_sql = f"""
                                CREATE USER IF NOT EXISTS {username}
                                PASSWORD = '{password}'
                                EMAIL = '{email}'
                                DEFAULT_ROLE = '{assigned_role}'
                                DEFAULT_WAREHOUSE = '{warehouse}';
                                """
                                session.sql(create_user_sql).collect()

                                # Step 2: Grant the role to the 
                                grant_role_sql = f"GRANT ROLE {assigned_role} TO USER {username};"
                                session.sql(grant_role_sql).collect()

                                st.success(f"✅ User '{username}' created successfully with role '{assigned_role}'")
                            except Exception as e:
                                st.error(f"❌ Error creating user: {str(e)}")

        
            with tab2:
                st.markdown("<h3 style='color:#ffffff; font-weight:bold; text-align:center;'>Role Management</h3>", unsafe_allow_html=True)
                with st.form("create_role_form"):
                    new_role_name = st.text_input("Role Name*")
                    
                    roles = get_roles()
                    role_options = [row['ROLE_NAME'] for row in roles] if roles else []
                    parent_roles = st.multiselect(
                        "Inherit From Existing Roles (Optional)",
                        options=role_options,
                        help="Optional: This role will inherit privileges from selected roles"
                    )
                    
                    if st.form_submit_button("Create Role"):
                        if not new_role_name:
                            st.warning("⚠️ Please provide a role name")
                        else:
                            try:
                                session.sql(f"CREATE ROLE IF NOT EXISTS {new_role_name}").collect()
                                for parent_role in parent_roles:
                                    session.sql(f"GRANT ROLE {parent_role} TO ROLE {new_role_name}").collect()
                                st.success(f"✅ Role '{new_role_name}' created successfully")
                            except Exception as e:
                                st.error(f"❌ Error creating role: {str(e)}")
                                session.sql(f"DROP ROLE IF EXISTS {new_role_name}").collect()

            with tab3:
                # Initialize session state for tracking progress
                if 'rbac_current_level' not in st.session_state:
                    st.session_state.rbac_current_level = "DATABASE"
                    st.session_state.rbac_selected_db = None
                    st.session_state.rbac_selected_schema = None
                    st.session_state.rbac_selected_object = None
                    st.session_state.rbac_granted_privileges = {}
                    st.session_state.rbac_show_review = False

                # Main privilege management form
                st.markdown("<h2 style='color:#ffffff; font-weight:bold; text-align:center;'>Snowflake RBAC Management</h2>", unsafe_allow_html=True)

                # Step 1: Role Selection
                roles = get_roles()
                role_options = [row['ROLE_NAME'] for row in roles] if roles else []
                selected_role = st.selectbox("1. Select Role to Manage", options=role_options, key="rbac_role_select")

                # Horizontal stepper to show progress
                levels = ["DATABASE", "SCHEMA", "OBJECT"]
                current_index = levels.index(st.session_state.rbac_current_level)
                stepper = st.columns(len(levels))
                for i, level in enumerate(levels):
                    with stepper[i]:
                        if i < current_index:
                            st.success(f"✓ {level}")
                        elif i == current_index:
                            st.info(f"➤ {level}")
                        else:
                            st.write(f"{level}")

                # Dynamic form based on current level
                with st.form("rbac_flow_form"):
                    if st.session_state.rbac_current_level == "DATABASE":
                        st.subheader("Database Level Privileges")
                        databases = get_snowflake_objects("DATABASE")
                        selected_db = st.selectbox("Select Database", options=databases, key="rbac_db_select")
                        
                        db_privileges = get_available_privileges("DATABASE")
                        selected_privileges = st.multiselect(
                            "Select Privileges to Grant",
                            options=db_privileges,
                            default=st.session_state.rbac_granted_privileges.get("DATABASE", [])
                        )
                        
                        if st.form_submit_button("Continue to Schema Level"):
                            st.session_state.rbac_selected_db = selected_db
                            st.session_state.rbac_granted_privileges["DATABASE"] = selected_privileges
                            st.session_state.rbac_current_level = "SCHEMA"
                    
                    elif st.session_state.rbac_current_level == "SCHEMA":
                        st.subheader("Schema Level Privileges")
                        schemas = get_snowflake_objects("SCHEMA", st.session_state.rbac_selected_db)
                        selected_schema = st.selectbox("Select Schema", options=schemas, key="rbac_schema_select")
                        
                        schema_privileges = get_available_privileges("SCHEMA")
                        selected_privileges = st.multiselect(
                            "Select Privileges to Grant",
                            options=schema_privileges,
                            default=st.session_state.rbac_granted_privileges.get("SCHEMA", [])
                        )
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.form_submit_button("← Back to Database"):
                                st.session_state.rbac_current_level = "DATABASE"
                        with col2:
                            if st.form_submit_button("Continue to Object Level"):
                                st.session_state.rbac_selected_schema = selected_schema
                                st.session_state.rbac_granted_privileges["SCHEMA"] = selected_privileges
                                st.session_state.rbac_current_level = "OBJECT"
                    
                    elif st.session_state.rbac_current_level == "OBJECT":
                        st.subheader("Object Level Privileges")
                        object_type = st.selectbox("Object Type", ["TABLE", "VIEW"], key="rbac_object_type")
                        objects = get_snowflake_objects(object_type, f"{st.session_state.rbac_selected_db}.{st.session_state.rbac_selected_schema}")
                        selected_object = st.selectbox(f"Select {object_type}", options=objects, key="rbac_object_select")
                        
                        object_privileges = get_available_privileges(object_type)
                        selected_privileges = st.multiselect(
                            "Select Privileges to Grant",
                            options=object_privileges,
                            default=st.session_state.rbac_granted_privileges.get(object_type, [])
                        )
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.form_submit_button("← Back to Schema"):
                                st.session_state.rbac_current_level = "SCHEMA"
                        with col2:
                            if st.form_submit_button("Review and Apply"):
                                st.session_state.rbac_selected_object = selected_object
                                st.session_state.rbac_granted_privileges[object_type] = selected_privileges
                                st.session_state.rbac_show_review = True

                # Review and apply section
                if st.session_state.rbac_show_review:
                    st.markdown("---")
                    st.subheader("Review and Apply Privileges")
                    
                    st.write(f"**Role:** {selected_role}")
                    st.write(f"**Database:** {st.session_state.rbac_selected_db}")
                    st.write(f"**Schema:** {st.session_state.rbac_selected_schema}")
                    st.write(f"**Object:** {st.session_state.rbac_selected_object} ({st.session_state.get('rbac_object_type', 'TABLE')})")
                    
                    st.write("**Privileges to be granted:**")
                    for level, privs in st.session_state.rbac_granted_privileges.items():
                        if privs:
                            st.write(f"- {level}: {', '.join(privs)}")
                    
                    # Generate SQL statements
                    sql_statements = []
                    if "DATABASE" in st.session_state.rbac_granted_privileges:
                        for priv in st.session_state.rbac_granted_privileges["DATABASE"]:
                            sql = f"GRANT {priv} ON DATABASE {st.session_state.rbac_selected_db} TO ROLE {selected_role};"
                            sql_statements.append(sql)
                    
                    if "SCHEMA" in st.session_state.rbac_granted_privileges:
                        for priv in st.session_state.rbac_granted_privileges["SCHEMA"]:
                            sql = f"GRANT {priv} ON SCHEMA {st.session_state.rbac_selected_db}.{st.session_state.rbac_selected_schema} TO ROLE {selected_role};"
                            sql_statements.append(sql)
                    
                    if st.session_state.get('rbac_object_type') in st.session_state.rbac_granted_privileges:
                        obj_type = st.session_state.get('rbac_object_type', 'TABLE')
                        for priv in st.session_state.rbac_granted_privileges[obj_type]:
                            sql = f"GRANT {priv} ON {obj_type} {st.session_state.rbac_selected_db}.{st.session_state.rbac_selected_schema}.{st.session_state.rbac_selected_object} TO ROLE {selected_role};"
                            sql_statements.append(sql)
                    
                    st.code("\n".join(sql_statements), language="sql")
                    
                    if st.button("Apply Privileges"):
                        try:
                            for sql in sql_statements:
                                session.sql(sql).collect()
                            st.success("✅ Privileges granted successfully!")
                            
                            # Reset the flow
                            st.session_state.rbac_current_level = "DATABASE"
                            st.session_state.rbac_selected_db = None
                            st.session_state.rbac_selected_schema = None
                            st.session_state.rbac_selected_object = None
                            st.session_state.rbac_granted_privileges = {}
                            st.session_state.rbac_show_review = False
                        except Exception as e:
                            st.error(f"❌ Error applying privileges: {str(e)}")
                    
                    if st.button("← Start Over"):
                        st.session_state.rbac_current_level = "DATABASE"
                        st.session_state.rbac_selected_db = None
                        st.session_state.rbac_selected_schema = None
                        st.session_state.rbac_selected_object = None
                        st.session_state.rbac_granted_privileges = {}
                        st.session_state.rbac_show_review = False

    # Call the fragment in your main app
    user_management_fragment()


    # Section 2: Show All Users and Their Assigned Roles
    st.markdown(
        f"""
        <style>
        .workflow-container {{
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
        }}

        .workflow-text {{
            max-width: 100%;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    All Users and Their Assigned Roles
                </h1>
                <p class="heading-description">
                    Get a complete overview of users within your Snowflake account along with the roles they've been granted for secure and organized access control.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    user_roles_query = """
        SELECT
            u.NAME AS USER_NAME,
            u.EMAIL,
            g.ROLE AS ASSIGNED_ROLE,
            LISTAGG(
                'Privilege: ' || gr.PRIVILEGE || 
                ' | On: ' || gr.GRANTED_ON || 
                ' | Name: ' || gr.NAME, 
                '\n'
            ) AS ROLE_PRIVILEGES
        FROM
            SNOWFLAKE.ACCOUNT_USAGE.USERS u
        LEFT JOIN
            SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_USERS g
            ON u.NAME = g.GRANTEE_NAME
        LEFT JOIN
            SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_ROLES gr
            ON gr.grantee_name= g.ROLE
        WHERE
            u.DELETED_ON IS NULL
        GROUP BY
            u.NAME, u.EMAIL, g.ROLE
        ORDER BY
            u.NAME;

        """
        
    user_roles_df = session.sql(user_roles_query).to_pandas()
        
    if not user_roles_df.empty:
            st.dataframe(user_roles_df, use_container_width=True)
    else:
            st.warning("No active users found.")

        # --------------------------
        # Section 4: Access Audit Logs
        # --------------------------



    # --------------------------
    # Streamlit App Layout
    # --------------------------


        # Section 1: Access Audit Logs
    st.markdown(
        f"""
        <style>
        .workflow-container {{
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
        }}

        .workflow-text {{
            max-width: 100%;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Access Audit Logs
                </h1>
                <p class="heading-description">
                    Review user access patterns, logins, and critical actions performed in your Snowflake account. Ensure secure and compliant usage through detailed audit logs.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
            
        # Date range selector for audit logs
    from datetime import datetime, timedelta
    import pandas as pd
    import streamlit as st

    @st.fragment
    def audit_logs_fragment():
        col_audit1, col_audit2 = st.columns(2)

        with col_audit1:
            audit_start = st.date_input("Start Date", datetime.now() - timedelta(days=7), key="audit_start")

        with col_audit2:
            audit_end = st.date_input("End Date", datetime.now(), key="audit_end")

        # Query to fetch audit logs and last login times
        audit_query = f"""
            SELECT 
                g.GRANTEE_NAME AS USER_NAME,
                g.ROLE AS ROLE_NAME,
                g.CREATED_ON,
                g.GRANTED_BY,
                l.EVENT_TIMESTAMP AS LAST_LOGIN_TIME
            FROM 
                SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_USERS g
            LEFT JOIN 
                SNOWFLAKE.ACCOUNT_USAGE.LOGIN_HISTORY l ON g.GRANTEE_NAME = l.USER_NAME
            WHERE 
                g.CREATED_ON BETWEEN '{audit_start}' AND '{audit_end}'
                AND g.DELETED_ON IS NULL
            ORDER BY 
                g.CREATED_ON DESC
        """

        audit_logs = session.sql(audit_query).to_pandas()

        if not audit_logs.empty:
            audit_logs['CREATED_ON'] = pd.to_datetime(audit_logs['CREATED_ON']).dt.tz_convert('Asia/Kolkata')
            audit_logs['LAST_LOGIN_TIME'] = pd.to_datetime(audit_logs['LAST_LOGIN_TIME']).dt.tz_convert('Asia/Kolkata')

            st.subheader("Detailed Audit Logs")
            search_term = st.text_input("Search grants by user or role:")

            if search_term:
                filtered_logs = audit_logs[
                    audit_logs['USER_NAME'].str.contains(search_term, case=False, na=False) |
                    audit_logs['ROLE_NAME'].str.contains(search_term, case=False, na=False)
                ]
            else:
                filtered_logs = audit_logs

            st.dataframe(
                filtered_logs,
                column_config={
                    "CREATED_ON": st.column_config.DatetimeColumn("Grant Time (IST)", format="YYYY-MM-DD HH:mm"),
                    "LAST_LOGIN_TIME": st.column_config.DatetimeColumn("Last Login Time (IST)", format="YYYY-MM-DD HH:mm"),
                    "USER_NAME": "User Name",
                    "ROLE_NAME": "Role Name",
                    "GRANTED_BY": "Granted By"
                },
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("ℹ️ No access grants found for the selected period.")

    # ✅ Run the fragment
    audit_logs_fragment()



elif selected_page == "Account Details":
    # st.markdown("## Account Information")
    def fetch_account_details(session):
        query = """
            SELECT 
                ACCOUNT_NAME, 
                ORGANIZATION_NAME, 
                REGION,
                EDITION,
                CREATED_ON 
            FROM SNOWFLAKE.ORGANIZATION_USAGE.ACCOUNTS
        """
        data = session.sql(query).collect()
        df = pd.DataFrame(data, columns=["ACCOUNT_NAME", "ORGANIZATION_NAME", "REGION", "EDITION", "CREATED_ON"])
        return df

    # Title
    st.markdown(
        f"""
        <style>
        .workflow-container {{
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
        }}

        .workflow-text {{
            max-width: 100%;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Snowflake Account Details
                </h1>
                <p class="heading-description">
                    Get a comprehensive overview of your Snowflake account including organization name, account name, cloud provider, region, and edition.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    import streamlit as st

    # CSS & JavaScript for improved Snowflake-themed laptop
    st.markdown("""
        <style>
        /* Modern Snowflake-themed laptop */
        .laptop-container {
            display: flex;
            justify-content: center;
            margin: 2rem 0;
            perspective: 1000px;
        }
        
        .laptop {
            width: 700px;
            height: 450px;
            background: #f8f9fa;
            border-radius: 15px 15px 0 0;
            position: relative;
            box-shadow: 0 25px 60px rgba(29, 161, 242, 0.15);
            border: 1px solid #e1e4e8;
        }
        
        .laptop-top-bar {
            height: 30px;
            background: #1d1e22;
            border-radius: 15px 15px 0 0;
            display: flex;
            align-items: center;
            padding: 0 15px;
        }
        
        .laptop-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            margin-right: 8px;
        }
        
        .dot-red { background: #ff5f56; }
        .dot-yellow { background: #ffbd2e; }
        .dot-green { background: #27c93f; }
        
        .laptop-screen {
            position: absolute;
            top: 30px;
            left: 20px;
            right: 20px;
            bottom: 20px;
            background: #fff;
            border-radius: 5px;
            overflow: hidden;
            border: 1px solid #d0d7de;
            display: flex;
            flex-direction: column;
        }
        
        .screen-content {
            flex: 1;
            padding: 20px;
            color: #1d1e22;
            font-family: 'SF Mono', 'Courier New', monospace;
            overflow-y: auto;
            position: relative;
            background-color: #f6f8fa;
        }
        
        .account-details {
            background: #fff;
            padding: 20px;
            border-radius: 6px;
            border: 1px solid #e1e4e8;
            box-shadow: 0 1px 3px rgba(0,0,0,0.03);
            line-height: 1.8;
        }
        
        .detail-line {
            margin-bottom: 12px;
            display: flex;
        }
        
        .detail-label {
            color: #1a73e8;
            font-weight: 600;
            min-width: 140px;
            font-family: 'Segoe UI', sans-serif;
        }
        
        .detail-value {
            color: #24292e;
            flex: 1;
        }
        
        .copy-btn {
            position: absolute;
            top: 20px;
            right: 20px;
            background: #f6f8fa;
            color: #1a73e8;
            border: 1px solid #d0d7de;
            padding: 5px 15px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 13px;
            font-family: 'Segoe UI', sans-serif;
            transition: all 0.2s;
        }
        
        .copy-btn:hover {
            background: #1a73e8;
            color: white;
            border-color: #1a73e8;
        }
        
        .copy-btn.copied {
            background: #2e7d32;
            color: white;
            border-color: #2e7d32;
        }
        
        .status-bar {
            background: #1d1e22;
            padding: 8px 15px;
            font-size: 13px;
            display: flex;
            justify-content: space-between;
            color: #e1e4e8;
            font-family: 'SF Mono', 'Courier New', monospace;
            position: sticky;
            bottom: 0;
            z-index: 10;
        }
        
        .status-item {
            display: flex;
            align-items: center;
        }
        
        .snowflake-icon {
            color: #29b5f6;
            margin-right: 8px;
        }
        
        /* Snowflake brand colors and effects */
        .laptop:hover {
            box-shadow: 0 25px 60px rgba(29, 161, 242, 0.25);
        }
        
        /* Scrollbar styling */
        .screen-content::-webkit-scrollbar {
            width: 8px;
        }
        
        .screen-content::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 4px;
        }
        
        .screen-content::-webkit-scrollbar-thumb {
            background: #c1c1c1;
            border-radius: 4px;
        }
        
        .screen-content::-webkit-scrollbar-thumb:hover {
            background: #a8a8a8;
        }
        </style>

        <script>
        function copyToClipboard(elementId) {
            const element = document.getElementById(elementId);
            const text = element.innerText;
            navigator.clipboard.writeText(text).then(() => {
                const btn = document.querySelector(`button[onclick="copyToClipboard('${elementId}')"]`);
                btn.classList.add('copied');
                btn.textContent = 'Copied!';
                setTimeout(() => {
                    btn.classList.remove('copied');
                    btn.textContent = 'Copy';
                }, 2000);
            });
        }
        </script>
    """, unsafe_allow_html=True)

    # Fetch data
    df = fetch_account_details(session)

    # Render laptop screens for each account
    for index, row in df.iterrows():
        st.markdown(f"""
        <div class="laptop-container">
            <div class="laptop">
                <div class="laptop-top-bar">
                    <div class="laptop-dot dot-red"></div>
                    <div class="laptop-dot dot-yellow"></div>
                    <div class="laptop-dot dot-green"></div>
                </div>
                <div class="laptop-screen">
                    <div class="screen-content">
                        <button onclick="copyToClipboard('account-{index}')" class="copy-btn">Copy</button>
                        <div class="account-details" id="account-{index}">
                            <div class="detail-line">
                                <span class="detail-label">Organization:</span>
                                <span class="detail-value">{row['ORGANIZATION_NAME']}</span>
                            </div>
                            <div class="detail-line">
                                <span class="detail-label">Region:</span>
                                <span class="detail-value">{row['REGION']}</span>
                            </div>
                            <div class="detail-line">
                                <span class="detail-label">Edition:</span>
                                <span class="detail-value">{row['EDITION']}</span>
                            </div>
                            <div class="detail-line">
                                <span class="detail-label">Created On:</span>
                                <span class="detail-value">{row['CREATED_ON']}</span>
                            </div>
                            <div class="detail-line">
                                <span class="detail-label">Performance Tier:</span>
                                <span class="detail-value">Ultra | Enterprise</span>
                            </div>
                            <div class="detail-line">
                                <span class="detail-label">Snowflake Style:</span>
                                <span class="detail-value">High Performance, Low Cost</span>
                            </div>
                        </div>
                    </div>
                    <div class="status-bar">
                        <div class="status-item">
                            <span class="snowflake-icon">❄️</span>
                            <span>Snowflake Terminal</span>
                        </div>
                        <div class="status-item">
                            <span>{row['ACCOUNT_NAME']}</span>
                        </div>
                        <div class="status-item">
                            <span>Ready</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


elif selected_page == "Settings": 
        # Initialize session state for CRON job history
        st.markdown(
        f"""
        <style>
        .workflow-container {{
            padding: 32px 48px;
            background: #f8f9ff;
            font-family: 'Inter', sans-serif;
            margin: 24px 0;
        }}

        .workflow-text {{
            max-width: 100%;
        }}

        .snowflake-title {{
            font-size: 56px;
            font-weight: 800;
            line-height: 1;
            margin: 0 0 16px 0;
            letter-spacing: -1.2px;
            background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .heading-description {{
            font-size: 18px;
            color: #2e2e38;
            line-height: 1.5;
            margin-bottom: 24px;
            max-width: 90%;
            opacity: 0.9;
        }}
        </style>

        <div class="workflow-container">
            <div class="workflow-text">
                <h1 class="snowflake-title">
                    Schedule Your Analytics Refresh
                </h1>
                <p class="heading-description">
                    Set up and manage recurring refresh intervals for your analytics workflows to ensure your data stays up-to-date and decision-ready.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
            )

        import streamlit as st
        import pandas as pd
        from streamlit_extras.stylable_container import stylable_container

        # Initialize session state for CRON jobs
        if "cron_jobs" not in st.session_state:
            st.session_state.cron_jobs = []

        @st.fragment
        def cron_job_scheduler():
            """Fragment containing the CRON job scheduling form and history display"""
            with stylable_container(
                key="settings-card",
                css_styles="""
                    {   
                        background: linear-gradient(45deg, #00bfff 30%, #0066ff 70%);
                        padding: 2rem;
                        border-radius: 15px;
                        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
                        max-width: 800px;
                        margin: 3rem auto;
                        font-family: 'Arial', sans-serif;
                    }
                """
            ):
                with st.form(key='cron_schedule_form'):
                    st.markdown("<h4 style='color:white; font-weight:bold; font-size:19px;'>CRON Schedule for Analytics Summary Refresh</h4>", 
                            unsafe_allow_html=True)
                    
                    # Input fields in columns
                    col1, col2 = st.columns(2)
                    with col1:
                        minute = st.selectbox("Minute", options=[str(i) for i in range(60)], index=0)
                        hour = st.selectbox("Hour", options=[str(i) for i in range(24)], index=0)
                        day_of_month = st.selectbox("Day of the Month", options=["*"] + [str(i) for i in range(1, 32)], index=0)
                        month = st.selectbox("Month", options=["*"] + [str(i) for i in range(1, 13)], index=0)

                    with col2:
                        day_of_week = st.selectbox("Day of Week", 
                                                options=["*", "SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"], 
                                                index=0)
                        timezone = st.selectbox("Timezone", 
                                            options=["America/Los_Angeles", "UTC", "Europe/London", "Asia/Kolkata"])

                    # Form submit button
                    submitted = st.form_submit_button("Update Schedule")
                    
                    if submitted:
                        cron_expression = f"{minute} {hour} {day_of_month} {month} {day_of_week}"
                        
                        new_job = {
                            "SERIAL_NO": len(st.session_state.cron_jobs) + 1,
                            "SCHEDULED_TIME": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "COMPLETED_TIME": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "STATE": "SUCCEEDED",
                            "CRON_EXPRESSION": cron_expression,
                            "TIMEZONE": timezone
                        }
                        
                        st.session_state.cron_jobs.append(new_job)
                        st.success(f"Scheduled CRON Job: `{cron_expression}` in `{timezone}` timezone")

            # History display section
            st.markdown("<h4 style='color:#2FA4E7;'>Analytics Summary Refresh History <span style='color:orange'>(*latency up to 45 minutes)</span></h4>", 
                    unsafe_allow_html=True)


            if st.session_state.cron_jobs:
                df = pd.DataFrame(st.session_state.cron_jobs)
                st.dataframe(
                    df.style.set_properties(**{'background-color': '#2A2A2A', 'color': 'white'}),
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No scheduled jobs yet.")

        # Render the fragment
        cron_job_scheduler()

        
elif selected_page == "Logout":
    import streamlit as st
    from streamlit_extras.stylable_container import stylable_container

    # Snowflake Terminal UI CSS
    st.markdown("""
        <style>
        /* Modern Snowflake-themed terminal */
        .terminal-container {
            display: flex;
            justify-content: center;
            margin: 2rem 0;
        }
        
        .terminal {
            width: 450px;
            background: #1d1e22;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(29, 161, 242, 0.2);
            border: 1px solid #2d3a4a;
            overflow: hidden;
        }
        
        .terminal-header {
            height: 40px;
            background: #1a2639;
            display: flex;
            align-items: center;
            padding: 0 15px;
            border-bottom: 1px solid #2d3a4a;
        }
        
        .terminal-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            margin-right: 8px;
        }
        
        .dot-red { background: #ff5f56; }
        .dot-yellow { background: #ffbd2e; }
        .dot-green { background: #27c93f; }
        
        .terminal-body {
            padding: 40px;
            background: #1d1e22;
            text-align: center;
        }
        
        .login-title {
            font-size: 24px;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 40px;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-family: 'Inter', sans-serif;
        }
        
        .input-wrapper {
            position: relative;
            margin-bottom: 25px;
        }
        
        .input-icon {
            position: absolute;
            top: 50%;
            transform: translateY(-50%);
            width: 36px;
            height: 36px;
            background: #ffffff;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #1a73e8;
            font-size: 16px;
            z-index: 2;
        }
        
        .user-icon { left: 10px; }
        .lock-icon { right: 10px; }
        
        /* Streamlit input overrides - FIXED TEXT COLOR */
        .stTextInput>div>div>input {
            background: rgba(255,255,255,0.1) !important;
            border: 1px solid #3a4a5c !important;
            border-radius: 30px !important;
            padding: 14px 50px !important;
            color: white !important;  /* Fixed text color */
            width: 100% !important;
            box-sizing: border-box !important;
        }
        
        .stTextInput>div>div>input::placeholder {
            color: #aaaaaa !important;
        }
        
        .stTextInput>div>div>input:focus {
            border-color: #29b5f6 !important;
            box-shadow: none !important;
            color: black !important;
        }
        
        .stTextInput>div>div>label {
            display: none !important;
        }
        
        .stTextInput>div {
            width: 100% !important;
        }
        
        .login-button {
            background-color: #ffffff !important;
            color: #1a2639 !important;
            border: none !important;
            border-radius: 30px !important;
            padding: 16px !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            width: 100% !important;
            cursor: pointer !important;
            margin-top: 30px !important;
            transition: all 0.3s !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
        }
        
        .login-button:hover {
            background-color: #f0f0f0 !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2) !important;
        }
        
        .status-bar {
            background: #1a2639;
            padding: 10px 15px;
            font-size: 13px;
            display: flex;
            justify-content: space-between;
            color: #e1e4e8;
            font-family: 'SF Mono', 'Courier New', monospace;
            border-top: 1px solid #2d3a4a;
        }
        
        .snowflake-status {
            color: #29b5f6;
            display: flex;
            align-items: center;
        }
        
        .snowflake-icon {
            margin-right: 8px;
            font-size: 16px;
        }
        </style>
    """, unsafe_allow_html=True)

    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if "login_form_data" not in st.session_state:
        st.session_state.login_form_data = {"username": "", "password": ""}

    @st.fragment
    def login_terminal():
        """Isolated login terminal fragment that won't rerun the whole page"""
        with stylable_container(
            key="terminal-container",
            css_styles="""
                {
                    margin: 3rem auto;
                    max-width: 450px;
                }
            """
        ):
            st.markdown("""
            <div class="terminal">
                <div class="terminal-header">
                    <div class="terminal-dot dot-red"></div>
                    <div class="terminal-dot dot-yellow"></div>
                    <div class="terminal-dot dot-green"></div>
                </div>
                <div class="terminal-body">
                    <div class="login-title">User Login</div>
            """, unsafe_allow_html=True)
            
            # Use a form to prevent partial reruns
            with st.form(key="login_form"):
                # Username Input with Icon
                with st.container():
                    st.markdown('<div class="input-wrapper"><div class="input-icon user-icon">👤</div>', unsafe_allow_html=True)
                    username = st.text_input(
                        "Username", 
                        value=st.session_state.login_form_data["username"],
                        placeholder="Username", 
                        label_visibility="collapsed",
                        key="form_username"
                    )
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Password Input with Icon
                with st.container():
                    st.markdown('<div class="input-wrapper"><div class="input-icon lock-icon">🔒</div>', unsafe_allow_html=True)
                    password = st.text_input(
                        "Password", 
                        value=st.session_state.login_form_data["password"],
                        type="password", 
                        placeholder="Password", 
                        label_visibility="collapsed",
                        key="form_password"
                    )
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Form submit button
                submitted = st.form_submit_button("LOGIN", type="primary")
                
                if submitted:
                    st.session_state.login_form_data = {
                        "username": username,
                        "password": password
                    }
                    if username.strip() and password.strip():
                        st.session_state.authenticated = True
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Please enter both username and password")
            
            st.markdown("""
                </div>
                <div class="status-bar">
                    <div class="snowflake-status">
                        <span class="snowflake-icon">❄️</span>
                        <span>SNOWFLAKE TERMINAL</span>
                    </div>
                    <div>v2.1.0</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Render the login terminal fragment
    login_terminal()