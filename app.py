import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ============================================
# PAGE CONFIG
# ============================================
st.set_page_config(
    page_title="Bank Retention Analytics",
    page_icon="🏦",
    layout="wide"
)

# ============================================
# LIGHT & COLORFUL CSS THEME
# ============================================
st.markdown("""
<style>
    /* Main background - soft light gradient */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e4e8f0 100%);
    }
    
    /* Header - colorful gradient */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    /* KPI Cards - soft colorful */
    .kpi-card {
        background: white;
        padding: 15px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        transition: transform 0.2s;
        border-top: 4px solid #667eea;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    .kpi-value {
        font-size: 32px;
        font-weight: bold;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .kpi-label {
        font-size: 14px;
        color: #666;
        margin-top: 5px;
    }
    
    /* Insight Box - light blue */
    .insight-box {
        background: linear-gradient(135deg, #e8f4f8, #d4eaf7);
        padding: 15px;
        border-radius: 12px;
        border-left: 5px solid #667eea;
        color: #333;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }
    
    /* Risk Box - light red */
    .risk-box {
        background: linear-gradient(135deg, #ffe8e8, #ffd4d4);
        padding: 15px;
        border-radius: 12px;
        border-left: 5px solid #ff6b6b;
        color: #333;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }
    
    /* Sidebar styling - light */
    [data-testid="stSidebar"] {
        background: white;
        box-shadow: 2px 0 10px rgba(0,0,0,0.05);
    }
    
    [data-testid="stSidebar"] * {
        color: #333 !important;
    }
    
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stMultiSelect label,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stRadio label {
        color: #667eea !important;
        font-weight: bold;
    }
    
    /* Buttons - colorful */
    .stButton button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border-radius: 25px;
        border: none;
        padding: 8px 25px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton button:hover {
        background: linear-gradient(135deg, #764ba2, #667eea);
        transform: scale(1.02);
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 28px;
        font-weight: bold;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f0f2f6, #e4e8f0);
        border-radius: 10px;
        font-weight: bold;
        color: #667eea;
    }
    
    /* Headers */
    h1, h2, h3, h4 {
        color: #333 !important;
    }
    
    /* Dataframe */
    .dataframe {
        background: white;
        border-radius: 10px;
    }
    
    /* Info/Success/Warning boxes */
    .stAlert {
        border-radius: 10px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #f0f2f6, #e4e8f0);
        border-radius: 10px;
        color: #667eea;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================
st.markdown("""
<div class="main-header">
    <h1>🏦 Customer Engagement & Product Utilization Analytics</h1>
    <p>✨ Real-time Retention Intelligence Dashboard ✨</p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# ============================================
# LOAD DATA
# ============================================
@st.cache_data
def load_data():
    df = pd.read_csv('bank_churn_cleaned_final.csv')
    return df

df = load_data()

# ============================================
# SIDEBAR - FILTERS
# ============================================
st.sidebar.markdown("## 🔍 Filters")
st.sidebar.markdown("---")

# Reset button
if st.sidebar.button("🔄 Reset All Filters", use_container_width=True):
    st.rerun()

st.sidebar.markdown("---")

# Geography
geo_filter = st.sidebar.multiselect(
    "📍 Geography",
    options=['All'] + list(df['Geography'].unique()),
    default=['All']
)

# Gender
gender_filter = st.sidebar.multiselect(
    "👥 Gender",
    options=['All'] + list(df['Gender'].unique()),
    default=['All']
)

# Age Range
age_min, age_max = st.sidebar.slider(
    "📅 Age Range",
    min_value=int(df['Age'].min()),
    max_value=int(df['Age'].max()),
    value=(int(df['Age'].min()), int(df['Age'].max()))
)

# Products
products_filter = st.sidebar.multiselect(
    "📦 Number of Products",
    options=['All'] + sorted(df['NumOfProducts'].unique()),
    default=['All']
)

# Balance
balance_min, balance_max = st.sidebar.slider(
    "💰 Balance Range (₹)",
    min_value=0,
    max_value=int(df['Balance'].max()),
    value=(0, int(df['Balance'].max()))
)

# Activity Status
activity_filter = st.sidebar.radio(
    "⭐ Member Activity",
    options=['All', 'Active Only', 'Inactive Only'],
    horizontal=True
)

# ============================================
# APPLY FILTERS
# ============================================
filtered_df = df.copy()

if 'All' not in geo_filter:
    filtered_df = filtered_df[filtered_df['Geography'].isin(geo_filter)]

if 'All' not in gender_filter:
    filtered_df = filtered_df[filtered_df['Gender'].isin(gender_filter)]

filtered_df = filtered_df[(filtered_df['Age'] >= age_min) & (filtered_df['Age'] <= age_max)]

if 'All' not in products_filter:
    filtered_df = filtered_df[filtered_df['NumOfProducts'].isin(products_filter)]

filtered_df = filtered_df[(filtered_df['Balance'] >= balance_min) & (filtered_df['Balance'] <= balance_max)]

if activity_filter == 'Active Only':
    filtered_df = filtered_df[filtered_df['IsActiveMember'] == 1]
elif activity_filter == 'Inactive Only':
    filtered_df = filtered_df[filtered_df['IsActiveMember'] == 0]

# Show current filter status
st.sidebar.markdown("---")
st.sidebar.markdown(f"""
<div style="background: linear-gradient(135deg, #667eea20, #764ba220); padding: 10px; border-radius: 10px; text-align: center;">
    <b>📊 Current View</b><br>
    {len(filtered_df):,} / {len(df):,} customers
</div>
""", unsafe_allow_html=True)

# ============================================
# KPI SECTION - 8 CARDS
# ============================================
st.markdown("## 📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)
col5, col6, col7, col8 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{len(filtered_df):,}</div>
        <div class="kpi-label">Total Customers</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    churn = filtered_df['Exited'].mean() * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{churn:.1f}%</div>
        <div class="kpi-label">Churn Rate</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    active = filtered_df['IsActiveMember'].mean() * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{active:.1f}%</div>
        <div class="kpi-label">Active Members</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    avg_products = filtered_df['NumOfProducts'].mean()
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{avg_products:.2f}</div>
        <div class="kpi-label">Avg Products</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    card_holders = filtered_df['HasCrCard'].mean() * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{card_holders:.1f}%</div>
        <div class="kpi-label">Credit Card Holders</div>
    </div>
    """, unsafe_allow_html=True)

with col6:
    retention = (1 - filtered_df['Exited'].mean()) * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{retention:.1f}%</div>
        <div class="kpi-label">Retention Rate</div>
    </div>
    """, unsafe_allow_html=True)

with col7:
    avg_age = filtered_df['Age'].mean()
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{avg_age:.0f}</div>
        <div class="kpi-label">Avg Age (years)</div>
    </div>
    """, unsafe_allow_html=True)

with col8:
    avg_balance = filtered_df['Balance'].mean()
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">₹{avg_balance:,.0f}</div>
        <div class="kpi-label">Avg Balance</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================
# ROW 1 - PRODUCT ANALYSIS
# ============================================
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📈 Churn Rate by Number of Products")
    prod_churn = filtered_df.groupby('NumOfProducts')['Exited'].mean() * 100
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    colors = ['#ff6b6b', '#feca57', '#48dbfb', '#ff9ff3']
    bars = ax1.bar(prod_churn.index.astype(str), prod_churn.values, color=colors, edgecolor='white', linewidth=2)
    ax1.set_xlabel('Number of Products', fontsize=12)
    ax1.set_ylabel('Churn Rate (%)', fontsize=12)
    ax1.set_title('Churn Rate by Product Count', fontsize=14, fontweight='bold')
    ax1.set_facecolor('#f8f9fa')
    for i, v in enumerate(prod_churn.values):
        ax1.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=11)
    st.pyplot(fig1)
    
    st.markdown(f"""
    <div class="insight-box">
        <b>💡 Key Insight:</b> Customers with 2-3 products have only <b>{prod_churn[2] if 2 in prod_churn else 0:.1f}%</b> churn 
        compared to <b>{prod_churn[1] if 1 in prod_churn else 0:.1f}%</b> for single product customers.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🎯 Engagement Profile Analysis")
    profile_churn = filtered_df.groupby('EngagementProfile')['Exited'].mean() * 100
    profile_churn = profile_churn.sort_values(ascending=False)
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    colors2 = ['#ff6b6b', '#ee5a24', '#feca57', '#48dbfb', '#1dd1a1']
    bars2 = ax2.barh(profile_churn.index, profile_churn.values, color=colors2, edgecolor='white', linewidth=2)
    ax2.set_xlabel('Churn Rate (%)', fontsize=12)
    ax2.set_title('Churn Rate by Engagement Profile', fontsize=14, fontweight='bold')
    ax2.set_facecolor('#f8f9fa')
    for i, (idx, val) in enumerate(profile_churn.items()):
        ax2.text(val + 1, i, f'{val:.1f}%', va='center', fontweight='bold', fontsize=11)
    st.pyplot(fig2)
    
    st.markdown(f"""
    <div class="insight-box">
        <b>💡 Key Insight:</b> Inactive customers are <b>{profile_churn['Inactive Disengaged']/profile_churn['Active Engaged']:.1f}x</b> 
        more likely to churn than active engaged customers.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================
# ROW 2 - GEOGRAPHY, GENDER, CREDIT CARD
# ============================================
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🌍 Churn by Geography")
    geo_churn = filtered_df.groupby('Geography')['Exited'].mean() * 100
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    colors3 = ['#3498db', '#e74c3c', '#2ecc71']
    bars3 = ax3.bar(geo_churn.index, geo_churn.values, color=colors3, edgecolor='white', linewidth=2)
    ax3.set_ylabel('Churn Rate (%)', fontsize=11)
    ax3.set_facecolor('#f8f9fa')
    for i, (idx, val) in enumerate(geo_churn.items()):
        ax3.text(i, val + 1, f'{val:.1f}%', ha='center', fontweight='bold')
    st.pyplot(fig3)

with col2:
    st.markdown("### 👥 Churn by Gender")
    gender_churn = filtered_df.groupby('Gender')['Exited'].mean() * 100
    fig4, ax4 = plt.subplots(figsize=(6, 4))
    colors4 = ['#3498db', '#e91e63']
    bars4 = ax4.bar(gender_churn.index, gender_churn.values, color=colors4, edgecolor='white', linewidth=2)
    ax4.set_ylabel('Churn Rate (%)', fontsize=11)
    ax4.set_facecolor('#f8f9fa')
    for i, (idx, val) in enumerate(gender_churn.items()):
        ax4.text(i, val + 1, f'{val:.1f}%', ha='center', fontweight='bold')
    st.pyplot(fig4)

with col3:
    st.markdown("### 💳 Credit Card Impact")
    card_churn = filtered_df.groupby('HasCrCard')['Exited'].mean() * 100
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    colors5 = ['#ff6b6b', '#51cf66']
    bars5 = ax5.bar(['No Card', 'Has Card'], card_churn.values, color=colors5, edgecolor='white', linewidth=2)
    ax5.set_ylabel('Churn Rate (%)', fontsize=11)
    ax5.set_facecolor('#f8f9fa')
    for i, v in enumerate(card_churn.values):
        ax5.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')
    st.pyplot(fig5)

st.markdown("---")

# ============================================
# ROW 3 - AGE ANALYSIS & RSI
# ============================================
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📊 Age vs Churn Analysis")
    age_bins = pd.cut(filtered_df['Age'], bins=10)
    age_churn = filtered_df.groupby(age_bins, observed=False)['Exited'].mean() * 100
    fig6, ax6 = plt.subplots(figsize=(10, 5))
    ax6.plot(range(len(age_churn)), age_churn.values, marker='o', linewidth=2, markersize=8, color='#e74c3c')
    ax6.fill_between(range(len(age_churn)), age_churn.values, alpha=0.3, color='#e74c3c')
    ax6.set_xticks(range(len(age_churn)))
    ax6.set_xticklabels([f'{int(bin.left)}-{int(bin.right)}' for bin in age_churn.index], rotation=45)
    ax6.set_xlabel('Age Group', fontsize=12)
    ax6.set_ylabel('Churn Rate (%)', fontsize=12)
    ax6.set_title('Churn Rate by Age Group', fontsize=14, fontweight='bold')
    ax6.grid(True, alpha=0.3)
    ax6.set_facecolor('#f8f9fa')
    st.pyplot(fig6)

with col2:
    st.markdown("### 🏆 Relationship Strength Index (RSI)")
    fig7, ax7 = plt.subplots(figsize=(10, 5))
    rsi_data = [filtered_df[filtered_df['Exited']==0]['RSI'], filtered_df[filtered_df['Exited']==1]['RSI']]
    bp = ax7.boxplot(rsi_data, labels=['Retained ✅', 'Churned ❌'], patch_artist=True)
    bp['boxes'][0].set_facecolor('#1dd1a1')
    bp['boxes'][0].set_edgecolor('#2ecc71')
    bp['boxes'][1].set_facecolor('#ff6b6b')
    bp['boxes'][1].set_edgecolor('#e74c3c')
    ax7.set_ylabel('RSI Score (0-1)', fontsize=12)
    ax7.set_title('Higher RSI = Stronger Customer Relationship', fontsize=14, fontweight='bold')
    ax7.set_facecolor('#f8f9fa')
    st.pyplot(fig7)
    
    rsi_retained = filtered_df[filtered_df['Exited']==0]['RSI'].mean()
    rsi_churned = filtered_df[filtered_df['Exited']==1]['RSI'].mean()
    st.markdown(f"""
    <div class="insight-box">
        <b>💡 Key Insight:</b> Retained customers have <b>{rsi_retained:.2f} RSI</b> vs 
        <b>{rsi_churned:.2f} RSI</b> for churned customers.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================
# ROW 4 - HIGH-RISK CUSTOMERS
# ============================================
st.markdown("## ⚠️ High-Value Disengaged Customers - Critical Risk")

balance_80th = filtered_df['Balance'].quantile(0.8)
high_risk = filtered_df[
    (filtered_df['Balance'] > balance_80th) & 
    (filtered_df['IsActiveMember'] == 0) &
    (filtered_df['NumOfProducts'] <= 2)
]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🔴 Total at Risk", f"{len(high_risk)}", delta="High Priority")

with col2:
    risk_churn = high_risk['Exited'].mean() * 100 if len(high_risk) > 0 else 0
    st.metric("⚠️ Their Churn Rate", f"{risk_churn:.1f}%")

with col3:
    avg_risk_balance = high_risk['Balance'].mean() if len(high_risk) > 0 else 0
    st.metric("💰 Avg Balance", f"₹{avg_risk_balance:,.0f}")

with col4:
    risk_vs_normal = (risk_churn / filtered_df['Exited'].mean() * 100) if filtered_df['Exited'].mean() > 0 else 0
    st.metric("📈 Risk Factor", f"{risk_vs_normal:.0f}x")

if len(high_risk) > 0:
    st.dataframe(high_risk[['CustomerId', 'Surname', 'Balance', 'NumOfProducts', 'Geography', 'Age']].head(20), use_container_width=True)
    
    csv = high_risk.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download High-Risk Customers List (CSV)",
        data=csv,
        file_name="high_risk_customers.csv",
        mime="text/csv",
    )
else:
    st.success("✅ No high-risk customers in current filter selection")

st.markdown("---")

# ============================================
# ROW 5 - RECOMMENDATIONS
# ============================================
st.markdown("## 💡 Actionable Business Recommendations")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("**🎯 Immediate Action - High-Risk**")
    st.write(f"• **{len(high_risk)} customers** need immediate attention")
    st.write("• Call them personally")
    st.write("• Assign relationship manager")
    st.write("• Offer premium credit card")

with col2:
    st.success("**📈 Cross-Sell Opportunity**")
    cross_target = filtered_df[(filtered_df['IsActiveMember'] == 1) & (filtered_df['NumOfProducts'] == 1)]
    st.write(f"• **{len(cross_target)} active customers** with 1 product")
    st.write("• Offer insurance product")
    st.write("• Bundle savings + credit card")
    st.write("• 20% lower churn after 2nd product")

with col3:
    st.warning("**🏆 Loyalty Program**")
    loyal = filtered_df[(filtered_df['NumOfProducts'] >= 2) & (filtered_df['Exited'] == 0)]
    st.write(f"• **{len(loyal)} loyal customers** identified")
    st.write("• Points for transactions")
    st.write("• Exclusive benefits")
    st.write("• Referral rewards")

st.markdown("---")

# ============================================
# ROW 6 - SUMMARY STATISTICS
# ============================================
st.markdown("## 📋 Summary Statistics")

with st.expander("📊 Click to view Detailed Summary Statistics", expanded=False):
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**📈 Dataset Overview**")
        st.write(f"• Total Customers: **{len(filtered_df):,}**")
        st.write(f"• Churned Customers: **{filtered_df['Exited'].sum():,}**")
        st.write(f"• Retention Rate: **{(1-filtered_df['Exited'].mean())*100:.1f}%**")
        st.write(f"• Active Members: **{filtered_df['IsActiveMember'].mean()*100:.1f}%**")
        st.write(f"• Avg Tenure: **{filtered_df['Tenure'].mean():.1f} years**")
        st.write(f"• Avg Credit Score: **{filtered_df['CreditScore'].mean():.0f}**")
    
    with col2:
        st.markdown("**💰 Financial Summary**")
        st.write(f"• Avg Balance: **₹{filtered_df['Balance'].mean():,.0f}**")
        st.write(f"• Avg Salary: **₹{filtered_df['EstimatedSalary'].mean():,.0f}**")
        st.write(f"• Total Balance: **₹{filtered_df['Balance'].sum():,.0f}**")
        st.write(f"• Avg Age: **{filtered_df['Age'].mean():.1f} years**")
        st.write(f"• Avg Products: **{filtered_df['NumOfProducts'].mean():.2f}**")
        st.write(f"• Credit Card Holders: **{filtered_df['HasCrCard'].mean()*100:.1f}%**")

# ============================================
# FOOTER
# ============================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 15px; background: linear-gradient(135deg, #f0f2f6, #e4e8f0); border-radius: 10px;">
    <p style="color: #667eea;">🏦 Bank Customer Retention Analytics | Real-time Intelligence Dashboard</p>
    <p style="color: #764ba2; font-size: 12px;">Built with Streamlit | All KPIs in One Place</p>
</div>
""", unsafe_allow_html=True)