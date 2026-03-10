# Ola Ride Insights

**Domain:** Ride-Sharing & Mobility Analytics
**Skills Takeaway:** SQL querying, data preprocessing, Power BI visualization, Streamlit app development, and business intelligence insights.

---

## 📌 Problem Statement

The rise of ride-sharing platforms has transformed urban mobility, offering convenience and affordability to millions of users. OLA, a leading ride-hailing service, generates vast amounts of data related to ride bookings, driver availability, fare calculations, and customer preferences. However, deriving actionable insights from this data remains a challenge.

To enhance operational efficiency, improve customer satisfaction, and optimize business strategies, this project focuses on analyzing OLA’s ride-sharing data. By leveraging data analytics, visualization techniques, and interactive applications, the goal is to extract meaningful insights that can drive data-informed decisions.

The project involves cleaning and processing raw ride data, performing exploratory data analysis (EDA), developing a dynamic Power BI dashboard, and creating a Streamlit-based web application to present key findings in an interactive and user-friendly manner.

---

## 💼 Business Use Cases

- **Peak Demand & Driver Allocation:** Identifying peak demand hours and optimizing driver allocation across locations.
- **Customer Behavior:** Analyzing customer behavior to formulate personalized marketing and engagement strategies.
- **Pricing Patterns:** Understanding pricing trends and evaluating the effectiveness of surge pricing.
- **Anomaly Detection:** Detecting anomalies or fraudulent activities in the ride data.

---

## 🚀 Approach

1. **Data Understanding & Exploration**
   - Load and examine the dataset structure.
   - Identify key variables like ride status, payment method, and ratings.
   - Perform initial exploratory data analysis (EDA).
2. **Data Cleaning & Preprocessing**
   - Handle missing or inconsistent values.
   - Convert data types and standardize formats.
   - Create derived features for better insights.
3. **SQL Query Development**
   - Write queries to extract insights (e.g., ride trends, cancellations, ratings).
   - Optimize queries for performance and accuracy.
   - Validate results against the dataset.
4. **Power BI Dashboard Creation**
   - Design interactive visualizations for ride trends, revenue, and cancellations.
   - Use filters and slicers for dynamic data exploration.
   - Integrate KPIs and metrics for actionable business insights.
5. **Streamlit Application Development**
   - Create a user-friendly UI to display SQL query results.
   - Implement interactive filters and search options.
   - Embed Power BI visuals (or recreate them using Plotly/Streamlit components) into the app for a complete analytics experience.
6. **Project Documentation & Deployment**
   - Document insights, queries, and dashboard explanations.
   - Ensure the Streamlit app is deployed and accessible.
   - Present findings with business-oriented storytelling.

---

## 📊 Dashboard Segregation & Views

The front-end Web Application and/or Dashboard is cleanly segmented into the following views:

1. **Overall**
   - Ride Volume Over Time
   - Booking Status Breakdown
2. **Vehicle Type**
   - Top 5 Vehicle Types by Ride Distance
3. **Revenue**
   - Revenue by Payment Method
   - Top 5 Customers by Total Booking Value
   - Ride Distance Distribution Per Day
4. **Cancellation**
   - Cancelled Rides Reasons (Customer)
   - Cancelled Rides Reasons (Drivers)
5. **Ratings**
   - Driver Ratings
   - Customer Ratings

---

## 💻 SQL Key Analytical Questions

1. Retrieve all successful bookings.
2. Find the average ride distance for each vehicle type.
3. Get the total number of cancelled rides by customers.
4. List the top 5 customers who booked the highest number of rides.
5. Get the number of rides cancelled by drivers due to personal and car-related issues.
6. Find the maximum and minimum driver ratings for Prime Sedan bookings.
7. Retrieve all rides where payment was made using UPI.
8. Find the average customer rating per vehicle type.
9. Calculate the total booking value of rides completed successfully.
10. List all incomplete rides along with the reason.

## 📊 Power BI Analytics Questions

1. Ride Volume Over Time
2. Booking Status Breakdown
3. Top 5 Vehicle Types by Ride Distance
4. Average Customer Ratings by Vehicle Type
5. Canceled Rides Reasons
6. Revenue by Payment Method
7. Top 5 Customers by Total Booking Value
8. Ride Distance Distribution Per Day
9. Driver Ratings Distribution
10. Customer vs. Driver Ratings

---

## 🏆 Results & Evaluation

**Results:**
- Interactive dashboard and web application showcasing key insights.
- Streamlined access to booking trends, ratings, and revenue analytics.
- Data-driven and actionable insights for improving ride experience and service operational efficiency.

**Evaluation Metrics:**
- Accuracy of SQL queries and derived insights.
- Effectiveness, clarity, and aesthetic appeal of Power BI/Plotly visualizations.
- Usability, performance, and responsiveness of the Streamlit application.

---

## 🛠 Project Guidelines & Deliverables

**Project Deliverables:**
- Clean and optimized SQL queries files.
- Interactive and user-friendly Power BI dashboard file (`.pbix`).
- Streamlit application codebase following best practices (`app.py`, `requirements.txt`).

**Guidelines:**
- **Clean the dataset** – Handle missing values and format data properly.
- **Write SQL queries** – Extract insights using joins, aggregations, and filters.
- **Create Power BI dashboard** – Build interactive and clear visualizations.
- **Develop Streamlit app** – Display SQL results and dynamic visuals.
- **Follow coding standards** – Write clean, well-documented code with Git version control.
- **Submit project files** – Provide SQL queries, Power BI dashboard, and Streamlit app.
- **Present findings** – Explain insights with a business-focused approach.

**Timeline:** 
Must complete and submit within 7 days from the assigned date.

---

## ⚙️ Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/OLA-RIDE-Project-1.git
   cd OLA-RIDE-Project-1
   ```

2. **Create a Virtual Environment** (Optional but recommended)
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   Install the required Python packages using `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 How to Run the App

Once all dependencies are installed, you can launch the Streamlit dashboard by running:

```bash
streamlit run app.py
```

- Local URL: `http://localhost:8501`
- Use the sidebar to navigate through the *Overall*, *Vehicle Type*, *Revenue*, *Cancellation*, and *Ratings* sections to explore the analytical views.

---

## 🧰 Technical Tags

`Python` `Pandas` `NumPy` `Matplotlib` `Seaborn` `SQL` `Data Visualization` `Power BI` `Streamlit` `Data Cleaning` `Feature Engineering` `Exploratory Data Analysis (EDA)`
