# 🚀 QUICK START GUIDE

## 30-Second Setup

### **Option A: Interactive Dashboard (Recommended)**

```powershell
cd c:\DV
streamlit run dashboard/app.py
```

✅ Opens at: http://localhost:8501

### **Option B: Jupyter Notebook**

```powershell
cd c:\DV
jupyter notebook notebook/Flight_Delay_Analysis.ipynb
```

✅ Opens Jupyter in your browser

---

## ⚡ First Time Setup

### **Step 1: Install Dependencies (2 minutes)**

```powershell
pip install -r c:\DV\requirements.txt
```

Or install manually:

```powershell
pip install pandas numpy plotly streamlit jupyter jupyterlab statsmodels
```

### **Step 2: Navigate to Project**

```powershell
cd c:\DV
```

### **Step 3: Choose Your Path**

**A) For Interactive Exploration (Recommended):**
```powershell
streamlit run dashboard/app.py
```

**B) For Detailed Analysis:**
```powershell
jupyter lab notebook/
```

**C) For Traditional Notebook:**
```powershell
jupyter notebook notebook/
```

---

## 📊 Dashboard Features

Once Streamlit opens (http://localhost:8501):

✅ **Sidebar Filters:**
- Select airlines
- Choose days of week
- Set distance range

✅ **5 KPI Metrics Cards:**
- Total flights
- Avg delays
- Cancellations
- % delayed flights

✅ **10 Interactive Tabs:**
- Q1: Airlines
- Q2: Day of Week
- Q3: Airports
- Q4: Delay Causes
- Q5: Distance
- Q6: Time of Day
- Q7: Routes
- Q8: Correlation
- Q9: Cancellations
- Q10: Trends

✅ **Interactive Charts:**
- Zoom, pan, download
- Hover for details
- Responsive design

---

## 🔍 Key Commands Cheat Sheet

| Action | Command |
|--------|---------|
| **Start Dashboard** | `cd c:\DV && streamlit run dashboard/app.py` |
| **Start Jupyter Lab** | `cd c:\DV && jupyter lab` |
| **Start Jupyter Notebook** | `cd c:\DV && jupyter notebook notebook/` |
| **Install Dependencies** | `pip install -r requirements.txt` |
| **Check Python Version** | `python --version` |
| **List Installed Packages** | `pip list` |
| **Stop Running Server** | `Ctrl + C` in terminal |
| **Change Streamlit Port** | `streamlit run dashboard/app.py --server.port 8502` |

---

## 📁 What's Where

```
c:\DV\
├── dashboard/app.py              ← Streamlit dashboard code
├── notebook/Flight_Delay_Analysis.ipynb  ← Jupyter notebook
├── data/Flight_delay.csv         ← Dataset (484,551 flights)
├── images/                       ← Generated visualizations
├── README.md                     ← Full documentation (this file)
└── requirements.txt              ← Python dependencies
```

---

## ✅ Verify Installation

```powershell
python -c "import pandas, numpy, plotly, streamlit, statsmodels; print('✅ All packages ready!')"
```

Should output: `✅ All packages ready!`

---

## 🎯 Common Issues & Fixes

| Issue | Fix |
|-------|-----|
| **Port 8501 already in use** | `streamlit run dashboard/app.py --server.port 8502` |
| **Missing statsmodels** | `pip install statsmodels` |
| **No module 'streamlit'** | `pip install streamlit` |
| **Jupyter not found** | `pip install jupyter jupyterlab` |
| **Data file not found** | Ensure `Flight_delay.csv` in `c:\DV\data\` |

---

## 🌟 What to Expect

### **Dashboard:**
- Opens instantly
- Smooth tab switching
- Interactive filters
- Publication-ready charts
- Real-time metrics updates

### **Notebook:**
- 28 executable cells
- Step-by-step analysis
- 10 visualizations
- Statistical summaries
- Detailed explanations

---

## 📞 Need Help?

1. Check README.md for detailed documentation
2. Verify all packages installed: `pip list`
3. Check data file exists: `dir c:\DV\data\`
4. See Troubleshooting section in README.md

---

**🎉 You're ready to explore flight delays!**

Start with: `cd c:\DV && streamlit run dashboard/app.py`
