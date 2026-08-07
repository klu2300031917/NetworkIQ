# 📦 NetworkIQ - AI Powered Inventory Optimization System

## 🚀 Overview

NetworkIQ is an AI-powered inventory optimization and supply chain management system developed for a hackathon.

The system analyzes retail sales data, predicts product demand, identifies inventory shortages, recommends stock transfers between regions, and provides AI-powered insights through an interactive dashboard.

---

## 🎯 Problem Statement

Retail businesses often face:

- Overstocking
- Stock shortages
- Poor inventory placement
- High transfer costs
- Lack of intelligent inventory decisions

NetworkIQ helps optimize inventory placement and provides transfer recommendations to improve product availability while reducing operational costs.

---

# ✨ Features

## 📊 Interactive Dashboard

- KPI Cards
- Sales Analysis
- Profit Analysis
- Region Filters
- Category Filters
- Outlet Type Filters

---

## 📈 Demand Analysis

- Monthly Demand
- Product-wise Demand
- Region-wise Sales
- Category-wise Analysis

---

## 📦 Inventory Optimization

- Current Stock Simulation
- Demand vs Stock Analysis
- Inventory Shortage Detection
- Stock Difference Calculation

---

## 🚚 Transfer Recommendation

The system recommends:

- Which product requires transfer
- Required transfer quantity
- Region
- Outlet Type
- Transfer Priority

---

## 🤖 AI Supply Chain Assistant

(Work in Progress)

The assistant will answer supply chain questions using Google's Gemini AI.

Example Questions:

- Which region requires urgent inventory?
- Which products have the highest demand?
- Suggest inventory optimization strategy.
- Which category generated highest profit?
- How can inventory costs be reduced?

---

## 🤖 Multi-Agent Architecture

NetworkIQ follows a multi-agent workflow.

- 📈 Demand Agent
- 📦 Inventory Agent
- 🚚 Transfer Agent
- ✅ Audit Agent

Each agent performs a specialized task to improve decision making.

---

# 🏗️ System Architecture

```
                    Dataset
                       │
                       ▼
             Data Preprocessing
                       │
                       ▼
              Demand Analysis
                       │
                       ▼
         Inventory Optimization
                       │
                       ▼
      Transfer Recommendation
                       │
                       ▼
      AI Supply Chain Assistant
                       │
                       ▼
          Streamlit Dashboard
```

---

# 🛠️ Tech Stack

### Frontend

- Streamlit

### Backend

- Python

### Data Processing

- Pandas
- NumPy

### AI

- Google Gemini API (Planned)

### Visualization

- Streamlit Charts

---

# 📂 Project Structure

```
NetworkIQ/

│
├── agents/
│   ├── ai_recommendation.py
│   ├── audit_agent.py
│   ├── demand_agent.py
│   ├── inventory_agent.py
│   └── transfer_agent.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── store_sales_data.csv
│
├── models/
│   ├── demand_analysis.py
│   ├── demand_forecasting.py
│   ├── inventory_optimizer.py
│   ├── inventory_simulation.py
│   ├── preprocessing.py
│   └── stock_recommendation.py
│
├── utils/
│   └── data_analysis.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/klu2300031917/NetworkIQ.git
```

Move into project

```bash
cd NetworkIQ
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run dashboard/app.py
```

---

# 📊 Dashboard Features

- KPI Cards
- Sales Dashboard
- Profit Dashboard
- Inventory Dashboard
- Transfer Recommendations
- AI Insights
- AI Supply Chain Assistant
- Business Impact Metrics

---

# 📌 Future Enhancements

- Gemini AI Integration
- Real-Time Inventory Monitoring
- Demand Forecasting using Machine Learning
- Multi-Agent AI Coordination
- Route Optimization
- Warehouse Optimization
- PDF Report Generation
- ERP Integration
- Real-Time Database Support

---

# 👨‍💻 Team

Hackathon Team

- Member 1 – Inventory Optimization & Dashboard
- Member 2 – AI Integration & Multi-Agent Workflow

---

# 📜 License

This project was developed for educational and hackathon purposes.

---

# 🙏 Acknowledgements

- Google Gemini AI
- Streamlit
- Pandas
- NumPy
- Python Community
- Hackathon Organizers
