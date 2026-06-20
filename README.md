 # 🎬 Digital Content Performance & Mystery Channel Analytics

A creator analytics dashboard built using **Python** and **Streamlit** for data-driven optimization of video performance metrics and subscriber retention.

## 🚀 Features

* **Real-time KPI Tracking:** Instant visibility into Total Channel Views, Average Thumbnail CTR, and Total Subscribers Gained.
* **Content Theme Breakdown:** Bar chart comparing total views acquired across different video categories (Unsolved Mysteries, Educational Quizzes, Tech Tutorials, Dark Secrets History).
* **Thumbnail Performance Matrix:** Interactive scatter plot showing how Click-Through-Rate (CTR) affects video views, sized by watch time and color-coded by content theme.
* **Clean Dashboard Layout:** Side-by-side visual comparison panels for quick insights.

## 🛠️ Tech Stack

* **Language:** Python
* **Framework:** Streamlit
* **Libraries:** Pandas, NumPy, Plotly Express

## 💻 How to Run Locally

1. Clone this repository or download `app.py`.
2. Open your terminal and install dependencies:

   ```bash
   pip install streamlit pandas numpy plotly
   ```

3. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

4. Your default browser will open automatically at `http://localhost:8501` displaying the dashboard.

## 📊 Data

The app uses synthetic creator/channel data generated on the fly, containing:

* **Video_ID** – Unique video identifier
* **Video_Title** – Content theme/category
* **Views** – Total views per video (500–85,000)
* **CTR_Percentage** – Thumbnail click-through rate (2.5%–14.5%)
* **Watch_Time_Hours** – Total watch time in hours
* **Subscribers_Gained** – Net subscribers gained per video (can be negative)

> ⚠️ Note: This is synthetic/sample data for demonstration purposes only and does not represent a real YouTube channel.

## 📈 Usage

1. View top-level KPIs: Total Channel Views, Average Thumbnail CTR, and Total Subscribers Gained.
2. Check the **Video Category vs Engagement** bar chart to see which content themes drive the most views.
3. Use the **Thumbnail Performance Matrix** scatter plot to analyze the relationship between CTR, views, and watch time.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to open a pull request or file an issue.

## 📄 License

This project is open-source and available under the MIT License.
