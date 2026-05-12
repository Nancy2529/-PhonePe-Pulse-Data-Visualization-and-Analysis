# -PhonePe-Pulse-Data-Visualization-and-Analysis
This project is a PhonePe Pulse Data Visualization and Analysis Dashboard built using Python, Streamlit, MySQL, Plotly, Pandas, and Matplotlib.
The application provides interactive insights into:

📊 Transaction Data
👤 User Data
🛡️ Insurance Data

The dashboard allows users to analyze PhonePe digital payment trends across different states, districts, quarters, and pincodes in India.

🚀 Features
📊 Transaction Analysis
State-wise transaction analysis
District-wise transaction insights
Pincode-based transaction reports
Top transaction states and districts
Interactive choropleth maps
Quarterly transaction trends
👤 User Analysis
Registered user statistics
Brand-wise mobile usage analysis
District and pincode user reports
User growth analysis
User engagement insights
🛡️ Insurance Analysis
State-wise insurance transactions
District and pincode insurance reports
Insurance growth trends
Top insurance-performing states
📈 Visualizations
Interactive Plotly Maps
Bar Charts
Data Tables
Trend Analysis
Comparative Reports
🛠️ Technologies Used
Technology	Purpose
Python	Backend Programming
Streamlit	Web Application
MySQL	Database Management
Pandas	Data Processing
Plotly	Interactive Visualization
Matplotlib	Graph Plotting
Seaborn	Statistical Visualization
📂 Project Structure
PhonePe-Pulse/
│
├── phonepay.py               # Main Streamlit Application
├── phonepay.ipynb            # Jupyter Notebook
├── requirements.txt          # Required Libraries
├── README.md                 # Project Documentation
└── images/
    └── phonepayimage.png
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/PhonePe-Pulse.git
cd PhonePe-Pulse
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Setup MySQL Database

Create a MySQL database named:

CREATE DATABASE records;

Import all required tables into the database.

▶️ Run the Application
streamlit run phonepay.py
🗄️ Database Tables Used
agg_transaction_data
top_transaction_district_data
top_transaction_pincode_data
agg_user_data
top_user_district_data
top_user_pincode_data
agg_insurance_data
top_insurance_district_data
top_insurance_pincode_data
map_transaction_data
map_user_data
📊 Key Insights Generated
States with highest and lowest transaction amounts
Quarterly transaction trends
Top transaction districts and pincodes
User registration growth
Insurance transaction analysis
User engagement analysis
📸 Dashboard Preview
Main Dashboard
Interactive data filtering
Dynamic charts and maps
Multi-tab navigation
Reports Included
Transaction Reports
User Reports
Insurance Reports
Analytical Questions Dashboard
🔮 Future Enhancements
Real-time data integration
Machine learning predictions
Advanced analytics dashboard
Deployment on cloud platforms
Authentication system
👩‍💻 Author

Nancy

Data Science Enthusiast | Python Developer | Streamlit Developer
