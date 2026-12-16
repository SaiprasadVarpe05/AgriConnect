# 🌾 AgriConnect

**AgriConnect** is a lightweight, full-stack Farm Data Management and Direct Farmer-to-Consumer Marketplace built with **Python, Django, SQLite, HTML5, CSS3, and Vanilla JavaScript**.

## ✨ Features
- **Farmer Authentication & Profile:** Register, login/logout, update personal details, change password, and delete account.
- **Summary Dashboard:** Real-time overview of active crops, total income (₹), total expenses (₹), and net profit/loss.
- **Crop Lifecycle Tracking:** Add crops with planting and expected harvest dates, update status (`Planted`, `Growing`, `Harvested`), and delete records.
- **Expense & Sales Ledger:** Log farm expenses and harvest sales linked to specific crops.
- **Public Produce Marketplace:** Farmers list produce for sale; buyers search by crop name or city/village without requiring an account.

## 🛠️ Tech Stack
- **Backend:** Python 3, Django 6.1.4
- **Database:** SQLite
- **Frontend:** HTML5, Custom CSS3, Vanilla JavaScript

## 🚀 Setup & Installation (First Time)
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/AgriConnect.git
   cd AgriConnect
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # On Windows
   # source venv/bin/activate # On Mac/Linux
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run database migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
5. Open `http://127.0.0` in your browser.
