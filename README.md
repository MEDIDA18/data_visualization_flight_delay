# ✈️ Flight Delay Analysis Dashboard

A comprehensive exploratory data analysis (EDA) project analyzing flight delays across 484,551 flights from January to June 2019. Includes interactive Jupyter notebook and Streamlit dashboard with 10 analytical questions and publication-ready visualizations.

---

## 📊 Project Overview

This project answers 10 key analytical questions about flight delays:

1. **Q1**: Which Airlines Have the Highest Average Delays?
2. **Q2**: How Do Delays Vary by Day of the Week?
3. **Q3**: Which Airports Have the Highest Delays?
4. **Q4**: What Are the Primary Causes of Flight Delays?
5. **Q5**: How Does Flight Distance Affect Arrival Delays?
6. **Q6**: Which Times of Day Experience the Most Delays?
7. **Q7**: Which Routes Have the Worst Delay Performance?
8. **Q8**: Relationship Between Departure and Arrival Delays
9. **Q9**: Cancellation Code Distribution
10. **Q10**: How Has Delay Performance Trended Over Time?

---

## 📁 Project Structure

```
c:\DV\
├── data/
│   └── Flight_delay.csv          # Main dataset (484,551 flights)
├── notebook/
│   └── Flight_Delay_Analysis.ipynb  # Jupyter EDA notebook with all 10 Q&As
├── dashboard/
│   └── app.py                    # Streamlit interactive dashboard
├── images/                       # Generated HTML visualizations
│   ├── 01_airline_delays.html
│   ├── 02_day_of_week_delays.html
│   ├── 03_airport_cancellations.html
│   ├── 04_delay_causes.html
│   ├── 05_distance_vs_delay.html
│   ├── 06_time_of_day_delays.html
│   ├── 07_routes_delays.html
│   ├── 08_dep_arr_correlation.html
│   ├── 09_cancellation_codes.html
│   └── 10_temporal_trend.html
└── README.md                     # This file
```

---

## 🚀 Quick Start

### **Option 1: Run the Interactive Streamlit Dashboard (Recommended)**

```powershell
# Navigate to project directory
cd c:\DV

# Run the Streamlit dashboard
streamlit run dashboard/app.py
```

**Output**: Opens interactive dashboard at `http://localhost:8501`

- Browse all 10 analyses with interactive charts
- Filter by airlines, days of week, and distance range
- View real-time KPI metrics
- Download visualizations as PNG

---

### **Option 2: Run the Jupyter Notebook**

```powershell
# Navigate to project directory
cd c:\DV

# Start Jupyter Lab
jupyter lab notebook/

# Or start Jupyter Notebook
jupyter notebook notebook/
```

**Output**: Opens Jupyter interface in your browser

- Explore exploratory data analysis with step-by-step analysis
- Execute cells to generate all 10 visualizations
- Review statistical findings and insights
- See data transformations and aggregations

---

## 📋 Installation & Setup

### **Prerequisites**
- Python 3.7+ (tested on Python 3.13.2)
- pip (Python package manager)

### **Step 1: Install Required Packages**

```powershell
# Install all dependencies at once
pip install pandas numpy plotly streamlit jupyter jupyterlab statsmodels

# Or install from requirements (if available)
pip install -r requirements.txt
```

### **Step 2: Verify Installation**

```powershell
# Check Python version
python --version

# Verify key packages installed
python -c "import pandas, numpy, plotly, streamlit, statsmodels; print('✅ All packages installed')"
```

### **Step 3: Place Data File**

Ensure `Flight_delay.csv` exists in the `data/` folder:
```
c:\DV\data\Flight_delay.csv
```

---

## 🎯 Running Individual Components

### **Start Only the Streamlit Dashboard**

```powershell
cd c:\DV
streamlit run dashboard/app.py
```

**Dashboard Features:**
- Sidebar filters (Airlines, Day of Week, Distance)
- 5 KPI metrics cards
- 10 interactive tabs with Plotly visualizations
- Data tables and insights for each question
- Export capabilities

---

### **Start Only Jupyter Notebook**

```powershell
cd c:\DV\notebook
jupyter notebook Flight_Delay_Analysis.ipynb
```

**Notebook Features:**
- Step-by-step data exploration
- 28 executable cells
- 10 publication-ready visualizations
- Statistical summaries and insights
- Markdown documentation

---

### **Start Jupyter Lab (Enhanced Interface)**

```powershell
cd c:\DV
jupyter lab
```

---

## 📊 Key Findings Summary

From the analysis of 484,551 flights (Jan-Jun 2019):

| Metric | Value |
|--------|-------|
| **Average Arrival Delay** | 60.91 minutes |
| **Median Arrival Delay** | 42 minutes |
| **% Flights Delayed (>15 min)** | 97.31% |
| **Worst Day** | Tuesday (67.3 min avg) |
| **Best Time to Fly** | 5-8 AM (lowest delays) |
| **Worst Time to Fly** | 3:00 AM (208.92 min avg) |
| **Departure-Arrival Correlation** | r = 0.9489 (very strong) |
| **Top Delay Cause** | Late Aircraft (35.8%) |
| **Cancellation Rate** | 0% |

---

## 🛠️ System Requirements

| Requirement | Specification |
|------------|---------------|
| **OS** | Windows 10+ / macOS / Linux |
| **Python** | 3.7+ (recommended 3.10+) |
| **RAM** | 2+ GB recommended |
| **Disk Space** | ~500 MB for dependencies + data |
| **Browser** | Chrome, Firefox, Edge (for Streamlit) |

---

## 📦 Dependencies & Versions

```
pandas >= 1.0.0         # Data manipulation
numpy >= 1.19.0         # Numerical computing
plotly >= 5.0.0         # Interactive visualizations
streamlit >= 1.20.0     # Web dashboard framework
jupyter >= 1.0.0        # Notebook environment
jupyterlab >= 3.0.0     # Enhanced notebook UI
statsmodels >= 0.13.0   # Statistical analysis & OLS trendlines
```

---

## 🔧 Troubleshooting

### **Error: "No module named 'statsmodels'"**
```powershell
pip install statsmodels
```

### **Error: "No module named 'streamlit'"**
```powershell
pip install streamlit
```

### **Streamlit running on different port**
```powershell
streamlit run dashboard/app.py --server.port 8501
```

### **Jupyter port already in use**
```powershell
jupyter notebook --port 8889
```

### **Clear Streamlit cache if visualizations don't update**
```powershell
streamlit cache clear
```

---

## 📝 Command Reference

### **Common Commands**

| Task | Command |
|------|---------|
| Start Streamlit Dashboard | `cd c:\DV && streamlit run dashboard/app.py` |
| Start Jupyter Notebook | `cd c:\DV && jupyter notebook notebook/` |
| Start Jupyter Lab | `cd c:\DV && jupyter lab` |
| Install dependencies | `pip install pandas numpy plotly streamlit jupyter jupyterlab statsmodels` |
| Check installed packages | `pip list` |
| Check Python version | `python --version` |
| Create virtual environment | `python -m venv venv` |
| Activate venv (Windows) | `venv\Scripts\activate` |
| Deactivate venv | `deactivate` |

---

## 💾 Data Information

**Dataset**: `Flight_delay.csv`
- **Total Records**: 484,551 flights
- **Date Range**: January 1 - June 30, 2019
- **Columns**: 29 attributes
- **File Size**: ~100 MB
- **Format**: CSV (comma-separated values)

**Key Columns**:
- `ArrDelay`: Arrival delay in minutes
- `DepDelay`: Departure delay in minutes
- `Airline`: Carrier name
- `Distance`: Flight distance in miles
- `DayOfWeek`: Day of week (1-7)
- `Date`: Flight date
- `Origin`, `Dest`: Airport codes
- `Cancelled`: Cancellation flag
- `CarrierDelay`, `WeatherDelay`, `NASDelay`, `SecurityDelay`, `LateAircraftDelay`: Delay causes

---

## 🎓 How to Use

### **For Data Analysts**
1. Open the Jupyter notebook for detailed exploratory analysis
2. Review statistical summaries and methodologies
3. Modify visualizations or add custom analyses
4. Export results to HTML or PNG

### **For Stakeholders/Decision Makers**
1. Open the Streamlit dashboard
2. Use sidebar filters to explore specific scenarios
3. Hover over charts for detailed information
4. Download visualizations for presentations

### **For Developers**
1. Review `dashboard/app.py` for Streamlit implementation
2. Check `notebook/Flight_Delay_Analysis.ipynb` for data processing logic
3. Modify filters, visualizations, or add new analyses
4. Deploy to Streamlit Community Cloud for public access

---

## 📈 Visualization Types Used

- **Bar Charts**: Airlines, Days, Hours, Routes
- **Horizontal Bar Charts**: Airports, Routes (sorted)
- **Pie/Donut Charts**: Delay causes, Cancellation codes
- **Scatter Plots**: Distance vs Delay, Correlation analysis
- **Time Series**: Temporal trends with moving averages
- **Interactive Plotly Charts**: Zoom, pan, download, fullscreen

---

## 🌐 Deployment

### **Deploy to Streamlit Community Cloud**

1. Push code to GitHub repository
2. Visit [Streamlit Cloud](https://streamlit.io/cloud)
3. Click "Deploy an app"
4. Select your GitHub repo and `dashboard/app.py` as main file
5. Share public link with stakeholders

---

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Verify all dependencies are installed correctly
3. Ensure data file exists at `c:\DV\data\Flight_delay.csv`
4. Check Streamlit logs: `streamlit run dashboard/app.py --logger.level=debug`

---

## 📄 License

This project is provided for analysis and educational purposes.

---

## 🎉 Credits

Built with:
- **Pandas & NumPy**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **Streamlit**: Web dashboard framework
- **Jupyter**: Interactive notebooks

---

**Last Updated**: 2026-07-20  
**Status**: ✅ Production Ready
