# 💎 NexGen Mail Engine - AI-Powered Automation Dashboard

NexGen Mail Engine is a sophisticated **Email Automation Dashboard** built with **Python** and **Streamlit**. It is designed to provide a high-tech, data-driven interface for managing and monitoring batch email transmissions in a corporate or technical environment.

## 🚀 Key Features

*   **Neon Pro UI/UX:** A modern, dark-themed interface featuring glassmorphism effects, hover-glow metrics, and a  professional layout.
*   **Dynamic Analytics:** Interactive visualizations using Plotly to track delivery distribution and campaign priority ratios.
*   **Mission Control Center:** A dedicated execution hub to trigger batch transmissions with real-time progress bars and toast notifications.
*   **Operational Logs:** Integrated system logging that tracks every transmission attempt and system event for audit purposes.
*   **Modular Architecture:** Clean directory structure for easy scalability and maintenance.

## 🛠️ Tech Stack

*   **Frontend Framework:** Streamlit
*   **Data Manipulation:** Pandas
*   **Data Visualization:** Plotly Express
*   **Animations:** Lottie (JSON)
*   **Logging & OS:** Python Standard Libraries

## 📁 Project Structure

*   `app_dashboard.py`: The core application engine.
*   `data/`: Contains `contacts.csv` and `reminders.csv` for data management.
*   `logs/`: Stores `app.log` for real-time system monitoring.
*   `assets/`: Stores UI assets like `mail_animation.json`.
*   `templates/`: HTML email templates for personalized communication.

## ⚙️ Installation & Usage

1. **Download the Project:**
   Download the source code as a ZIP file from GitHub and extract it to local folder.

2. **Open Terminal:**
   Navigate to the project folder where `app_dashboard.py` is located.

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt

4. **Launch the Dashboard:**
   streamlit run app_dashboard.py