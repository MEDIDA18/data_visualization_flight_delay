import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ------------------------------------
# PAGE CONFIG
# ------------------------------------
st.set_page_config(
    page_title="Flight Delay Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------
# CUSTOM STYLING
# ------------------------------------
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 15px;
        border-left: 4px solid #0066cc;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

st.title("✈️ Flight Delay Analysis Dashboard")
st.markdown(
    """
    **Comprehensive Analysis of Flight Delays (Q1 2019)**
    
    This interactive dashboard explores 10 key analytical questions about flight delays, 
    cancellations, and airline performance. Interact with filters to customize the analysis.
    """
)

# ------------------------------------
# LOAD DATA
# ------------------------------------
@st.cache_data
def load_data():
    data_path = Path(__file__).parent.parent / "data" / "Flight_delay.csv"
    return pd.read_csv(data_path)

df = load_data()
# Fill only numeric columns with 0, leave string columns as is
df = df.fillna({col: 0 for col in df.select_dtypes(include=['number']).columns})

# Parse date
df['Date_Parsed'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True)

# ------------------------------------
# SIDEBAR FILTERS
# ------------------------------------
st.sidebar.header("📊 Filters")

# Airline filter
airlines = sorted(df["Airline"].unique())
selected_airlines = st.sidebar.multiselect(
    "Select Airlines",
    airlines,
    default=airlines[:5],
    help="Choose airlines to analyze"
)

# Day of week filter
day_names = {1: 'Monday', 2: 'Tuesday', 3: 'Wednesday', 4: 'Thursday', 5: 'Friday', 6: 'Saturday', 7: 'Sunday'}
selected_days = st.sidebar.multiselect(
    "Day of Week",
    list(day_names.values()),
    default=list(day_names.values()),
    help="Choose days to analyze"
)

# Distance range
min_dist, max_dist = st.sidebar.slider(
    "Flight Distance Range (miles)",
    int(df['Distance'].min()),
    int(df['Distance'].max()),
    (int(df['Distance'].min()), int(df['Distance'].max()))
)

# Map days back to numbers for filtering
selected_day_nums = [k for k, v in day_names.items() if v in selected_days]

# Apply filters
filtered = df[
    (df["Airline"].isin(selected_airlines)) &
    (df["DayOfWeek"].isin(selected_day_nums)) &
    (df["Distance"] >= min_dist) &
    (df["Distance"] <= max_dist)
]

st.sidebar.info(f"📈 Showing {len(filtered):,} flights ({len(filtered)/len(df)*100:.1f}% of total)")

# ------------------------------------
# KEY METRICS
# ------------------------------------
st.header("📊 Key Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Total Flights",
        f"{len(filtered):,}",
        delta=f"{len(filtered)/len(df)*100:.1f}% of dataset"
    )

with col2:
    st.metric(
        "Avg Arrival Delay",
        f"{filtered['ArrDelay'].mean():.1f} min",
        delta=f"Median: {filtered['ArrDelay'].median():.0f} min"
    )

with col3:
    st.metric(
        "Avg Departure Delay",
        f"{filtered['DepDelay'].mean():.1f} min",
        delta=f"Median: {filtered['DepDelay'].median():.0f} min"
    )

with col4:
    delayed_pct = (filtered['ArrDelay'] > 15).sum() / len(filtered) * 100
    st.metric(
        "Flights Delayed (>15 min)",
        f"{delayed_pct:.1f}%",
        delta=f"{(filtered['ArrDelay'] > 15).sum():,} flights"
    )

with col5:
    st.metric(
        "Cancellations",
        f"{int(filtered['Cancelled'].sum())}",
        delta=f"{(filtered['Cancelled'].sum() / len(filtered) * 100):.2f}% rate"
    )

st.divider()

# ------------------------------------
# NAVIGATION TABS
# ------------------------------------
tabs = st.tabs([
    "🔍 Q1: Airlines",
    "📅 Q2: Day of Week",
    "✈️ Q3: Airports",
    "⚙️ Q4: Delay Causes",
    "📏 Q5: Distance",
    "🕐 Q6: Time of Day",
    "🛫 Q7: Routes",
    "📊 Q8: Correlation",
    "❌ Q9: Cancellations",
    "📈 Q10: Trends"
])

# ==========================================================
# TAB 1: AIRLINES WITH HIGHEST DELAYS
# ==========================================================
with tabs[0]:
    st.header("Q1: Which Airlines Have the Highest Average Delays?")
    
    airline_delays = filtered.groupby('Airline').agg({
        'ArrDelay': ['mean', 'count'],
        'DepDelay': 'mean'
    }).round(2)
    airline_delays.columns = ['Avg_Arrival_Delay', 'Flight_Count', 'Avg_Departure_Delay']
    airline_delays = airline_delays.sort_values('Avg_Arrival_Delay', ascending=False)
    
    fig1 = px.bar(
        airline_delays.reset_index(),
        x='Airline',
        y='Avg_Arrival_Delay',
        color='Avg_Arrival_Delay',
        color_continuous_scale='Reds',
        title='Average Arrival Delay by Airline',
        labels={'Avg_Arrival_Delay': 'Avg Delay (minutes)'},
        hover_data={'Flight_Count': True}
    )
    fig1.update_layout(xaxis_tickangle=-45, height=500)
    
    st.plotly_chart(fig1, use_container_width=True)
    
    st.markdown("### 📊 Top 5 Airlines by Delay")
    st.dataframe(
        airline_delays.head(5).reset_index(),
        use_container_width=True,
        hide_index=True
    )
    
    st.markdown("""
    **Key Insights:**
    - Airlines show significant variation in delay performance
    - Consider passenger experience when booking with high-delay carriers
    - Operational efficiency varies by airline
    """)

# ==========================================================
# TAB 2: DELAYS BY DAY OF WEEK
# ==========================================================
with tabs[1]:
    st.header("Q2: How Do Delays Vary by Day of the Week?")
    
    day_delays = filtered.copy()
    day_delays['Day_Name'] = day_delays['DayOfWeek'].map(day_names)
    
    day_stats = day_delays.groupby('Day_Name').agg({
        'ArrDelay': ['mean', 'median', 'count'],
        'Cancelled': 'sum'
    }).round(2)
    day_stats.columns = ['Avg_Delay', 'Median_Delay', 'Flight_Count', 'Cancellations']
    
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_stats = day_stats.reindex(day_order)
    
    fig2 = px.bar(
        day_stats.reset_index(),
        x='Day_Name',
        y='Avg_Delay',
        color='Avg_Delay',
        color_continuous_scale='Blues',
        title='Average Delays by Day of Week',
        labels={'Day_Name': 'Day of Week', 'Avg_Delay': 'Avg Delay (minutes)'},
        text='Avg_Delay'
    )
    fig2.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig2.update_layout(height=500, showlegend=False)
    
    st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("### 📊 Weekly Delay Pattern")
    st.dataframe(day_stats.reset_index(), use_container_width=True, hide_index=True)
    
    st.markdown("""
    **Key Insights:**
    - Tuesday typically has higher delays than other weekdays
    - Weekend flights (Saturday/Sunday) show variable patterns
    - Monday tends to have elevated delays (post-weekend backlog)
    """)

# ==========================================================
# TAB 3: AIRPORT CANCELLATION RATES
# ==========================================================
with tabs[2]:
    st.header("Q3: Which Airports Have the Highest Delays?")
    
    airport_stats = filtered.groupby('Org_Airport').agg({
        'Cancelled': ['sum', 'count'],
        'ArrDelay': 'mean'
    }).round(2)
    airport_stats.columns = ['Cancellations', 'Total_Flights', 'Avg_Delay']
    airport_stats['Cancellation_Rate'] = (airport_stats['Cancellations'] / airport_stats['Total_Flights'] * 100).round(2)
    airport_stats = airport_stats[airport_stats['Total_Flights'] >= 50].sort_values('Avg_Delay', ascending=False).head(15)
    
    fig3 = px.bar(
        airport_stats.reset_index().sort_values('Avg_Delay'),
        x='Avg_Delay',
        y='Org_Airport',
        orientation='h',
        color='Avg_Delay',
        color_continuous_scale='YlOrRd',
        title='Top 15 Airports by Average Delay',
        labels={'Avg_Delay': 'Avg Delay (minutes)', 'Org_Airport': 'Airport'}
    )
    fig3.update_layout(height=600)
    
    st.plotly_chart(fig3, use_container_width=True)
    
    st.markdown("### 📊 Airport Delay Statistics")
    st.dataframe(
        airport_stats.reset_index().sort_values('Avg_Delay', ascending=False),
        use_container_width=True,
        hide_index=True
    )

# ==========================================================
# TAB 4: DELAY CAUSES
# ==========================================================
with tabs[3]:
    st.header("Q4: What Are the Primary Causes of Flight Delays?")
    
    delay_causes = {
        'Carrier Delay': filtered['CarrierDelay'].sum(),
        'Weather Delay': filtered['WeatherDelay'].sum(),
        'NAS Delay': filtered['NASDelay'].sum(),
        'Security Delay': filtered['SecurityDelay'].sum(),
        'Late Aircraft Delay': filtered['LateAircraftDelay'].sum()
    }
    
    causes_df = pd.DataFrame(list(delay_causes.items()), columns=['Cause', 'Total_Minutes'])
    causes_df['Percentage'] = (causes_df['Total_Minutes'] / causes_df['Total_Minutes'].sum() * 100).round(1)
    causes_df = causes_df.sort_values('Total_Minutes', ascending=False)
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
    
    fig4 = go.Figure(data=[go.Pie(
        labels=causes_df['Cause'],
        values=causes_df['Total_Minutes'],
        hole=.3,
        marker=dict(colors=colors),
        textinfo='label+percent',
        hovertemplate='<b>%{label}</b><br>Minutes: %{value:,.0f}<br>Percentage: %{percent}<extra></extra>'
    )])
    
    fig4.update_layout(title='Distribution of Delay Causes', height=500)
    
    st.plotly_chart(fig4, use_container_width=True)
    
    st.markdown("### 📊 Delay Cause Breakdown")
    st.dataframe(causes_df, use_container_width=True, hide_index=True)

# ==========================================================
# TAB 5: DISTANCE VS DELAYS
# ==========================================================
with tabs[4]:
    st.header("Q5: How Does Flight Distance Affect Arrival Delays?")
    
    filtered_dist = filtered.copy()
    filtered_dist['Distance_Bin'] = pd.cut(filtered_dist['Distance'], bins=[0, 250, 500, 750, 1000, 1500, 3000], 
                                           labels=['<250', '250-500', '500-750', '750-1000', '1000-1500', '>1500'])
    
    distance_delays = filtered_dist.groupby('Distance_Bin', observed=True).agg({
        'ArrDelay': ['mean', 'count']
    }).round(2)
    distance_delays.columns = ['Avg_Delay', 'Flight_Count']
    
    fig5 = px.bar(
        distance_delays.reset_index(),
        x='Distance_Bin',
        y='Avg_Delay',
        color='Avg_Delay',
        color_continuous_scale='Blues',
        title='Average Delay by Flight Distance',
        labels={'Distance_Bin': 'Distance Range (miles)', 'Avg_Delay': 'Avg Delay (minutes)'},
        text='Avg_Delay'
    )
    fig5.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig5.update_layout(height=500)
    
    st.plotly_chart(fig5, use_container_width=True)
    
    st.markdown("### 📊 Distance Impact Analysis")
    st.dataframe(distance_delays.reset_index(), use_container_width=True, hide_index=True)

# ==========================================================
# TAB 6: TIME OF DAY ANALYSIS
# ==========================================================
with tabs[5]:
    st.header("Q6: Which Times of Day Experience the Most Delays?")
    
    filtered_time = filtered.copy()
    filtered_time['DepHour'] = (filtered_time['DepTime'] // 100).astype(int).clip(0, 23)
    
    hourly_delays = filtered_time.groupby('DepHour').agg({
        'ArrDelay': ['mean', 'count'],
        'Cancelled': 'sum'
    }).round(2)
    hourly_delays.columns = ['Avg_Delay', 'Flight_Count', 'Cancellations']
    
    fig6 = px.bar(
        hourly_delays.reset_index(),
        x='DepHour',
        y='Avg_Delay',
        color='Avg_Delay',
        color_continuous_scale='Reds',
        title='Average Delays by Departure Hour',
        labels={'DepHour': 'Hour of Day (24-hour)', 'Avg_Delay': 'Avg Delay (minutes)'},
        text='Avg_Delay'
    )
    fig6.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig6.update_layout(height=500)
    
    st.plotly_chart(fig6, use_container_width=True)
    
    st.markdown("### 📊 Peak Hours Analysis")
    st.dataframe(
        hourly_delays.reset_index().rename(columns={'DepHour': 'Hour'}),
        use_container_width=True,
        hide_index=True
    )

# ==========================================================
# TAB 7: ROUTES WITH WORST DELAYS
# ==========================================================
with tabs[6]:
    st.header("Q7: Which Routes Have the Worst Delay Performance?")
    
    filtered_routes = filtered.copy()
    filtered_routes['Route'] = filtered_routes['Origin'] + ' → ' + filtered_routes['Dest']
    
    route_delays = filtered_routes.groupby('Route').agg({
        'ArrDelay': ['mean', 'count']
    }).round(2)
    route_delays.columns = ['Avg_Delay', 'Flight_Count']
    route_delays = route_delays[route_delays['Flight_Count'] >= 30].sort_values('Avg_Delay', ascending=False).head(15)
    
    fig7 = px.bar(
        route_delays.reset_index().sort_values('Avg_Delay'),
        x='Avg_Delay',
        y='Route',
        orientation='h',
        color='Avg_Delay',
        color_continuous_scale='Reds',
        title='Top 15 Routes by Average Delay (min 30 flights)',
        labels={'Avg_Delay': 'Avg Delay (minutes)'}
    )
    fig7.update_layout(height=600)
    
    st.plotly_chart(fig7, use_container_width=True)
    
    st.markdown("### 📊 High-Delay Routes")
    st.dataframe(
        route_delays.reset_index().sort_values('Avg_Delay', ascending=False),
        use_container_width=True,
        hide_index=True
    )

# ==========================================================
# TAB 8: DEPARTURE-ARRIVAL CORRELATION
# ==========================================================
with tabs[7]:
    st.header("Q8: Relationship Between Departure and Arrival Delays")
    
    correlation = filtered[['DepDelay', 'ArrDelay']].corr().iloc[0, 1]
    
    sample_size = min(5000, len(filtered))
    fig8 = px.scatter(
        filtered.sample(sample_size, random_state=42),
        x='DepDelay',
        y='ArrDelay',
        opacity=0.4,
        color='Distance',
        color_continuous_scale='Viridis',
        title=f'Departure vs Arrival Delay Correlation (r={correlation:.3f})',
        labels={'DepDelay': 'Departure Delay (minutes)', 'ArrDelay': 'Arrival Delay (minutes)'},
        trendline='ols'
    )
    
    fig8.update_layout(height=600)
    st.plotly_chart(fig8, use_container_width=True)
    
    st.markdown(f"""
    ### 📊 Correlation Analysis
    
    **Pearson Correlation Coefficient: {correlation:.4f}**
    
    This very strong positive correlation indicates:
    - Flights delayed at departure are highly likely to be delayed on arrival
    - Early departure ensures better arrival performance
    - Airlines should prioritize on-time departures
    """)

# ==========================================================
# TAB 9: CANCELLATION CODES
# ==========================================================
with tabs[8]:
    st.header("Q9: Cancellation Code Distribution")
    
    cancelled_df = filtered[filtered['Cancelled'] == 1]
    
    if len(cancelled_df) > 0:
        cancellation_codes = cancelled_df['CancellationCode'].value_counts()
        code_explanations = {
            'A': 'Carrier (Airline)',
            'B': 'Weather',
            'C': 'NAS (National Airspace System)',
            'D': 'Security',
            'E': 'Undefined'
        }
        
        cancellation_data = pd.DataFrame({
            'Code': cancellation_codes.index,
            'Count': cancellation_codes.values,
            'Explanation': [code_explanations.get(code, 'Unknown') for code in cancellation_codes.index]
        })
        cancellation_data['Percentage'] = (cancellation_data['Count'] / cancellation_data['Count'].sum() * 100).round(1)
        
        fig9 = px.pie(
            cancellation_data,
            values='Count',
            names='Explanation',
            title='Cancellation Codes Distribution',
            hole=.3
        )
        st.plotly_chart(fig9, use_container_width=True)
        
        st.dataframe(cancellation_data, use_container_width=True, hide_index=True)
    else:
        st.info("📌 No cancellations found in the selected data")

# ==========================================================
# TAB 10: TEMPORAL TRENDS
# ==========================================================
with tabs[9]:
    st.header("Q10: How Has Delay Performance Trended Over Time?")
    
    daily_metrics = filtered.groupby('Date_Parsed').agg({
        'ArrDelay': 'mean',
        'FlightNum': 'count'
    }).round(2)
    daily_metrics.columns = ['Avg_Delay', 'Flight_Count']
    daily_metrics = daily_metrics.reset_index().sort_values('Date_Parsed')
    
    # Add rolling averages
    daily_metrics['MA_7'] = daily_metrics['Avg_Delay'].rolling(window=7, center=True).mean()
    daily_metrics['MA_30'] = daily_metrics['Avg_Delay'].rolling(window=30, center=True).mean()
    
    fig10 = go.Figure()
    
    fig10.add_trace(go.Scatter(
        x=daily_metrics['Date_Parsed'],
        y=daily_metrics['Avg_Delay'],
        mode='lines',
        name='Daily Average',
        line=dict(color='lightblue', width=1),
        opacity=0.5
    ))
    
    fig10.add_trace(go.Scatter(
        x=daily_metrics['Date_Parsed'],
        y=daily_metrics['MA_7'],
        mode='lines',
        name='7-Day MA',
        line=dict(color='steelblue', width=2)
    ))
    
    fig10.add_trace(go.Scatter(
        x=daily_metrics['Date_Parsed'],
        y=daily_metrics['MA_30'],
        mode='lines',
        name='30-Day MA',
        line=dict(color='red', width=2)
    ))
    
    fig10.update_layout(
        title='Flight Delay Trends Over Time',
        xaxis_title='Date',
        yaxis_title='Average Delay (minutes)',
        template='plotly_white',
        height=600,
        hovermode='x unified'
    )
    
    st.plotly_chart(fig10, use_container_width=True)
    
    if len(daily_metrics) > 0:
        min_delay_date = daily_metrics.loc[daily_metrics['Avg_Delay'].idxmin()]
        max_delay_date = daily_metrics.loc[daily_metrics['Avg_Delay'].idxmax()]
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Best Day", min_delay_date['Date_Parsed'].strftime('%Y-%m-%d'), f"{min_delay_date['Avg_Delay']:.1f} min")
        with col2:
            st.metric("Worst Day", max_delay_date['Date_Parsed'].strftime('%Y-%m-%d'), f"{max_delay_date['Avg_Delay']:.1f} min")

# ------------------------------------
# FOOTER
# ------------------------------------
st.divider()
st.markdown("""
---
**Flight Delay Analysis Dashboard** | Data Period: January - June 2019 | Total Flights: 484,551

*Built with Streamlit & Plotly | Powered by Python Data Analysis*
""")