📊 AI Sales Forecasting & Business Analysis System

An AI-powered Sales Forecasting and Business Analysis application built using Python, FastAPI, MongoDB, and Google Gemini AI.

The system analyzes historical sales data, generates future sales forecasts, and provides actionable business recommendations. It also generates professional PDF reports containing sales insights, inventory strategies, marketing recommendations, product selling strategies, and customer communication guidance.

🚀 Project Overview

The AI Sales Forecasting System helps businesses understand their sales performance and make better business decisions using Artificial Intelligence.

Users can register and log in to the application, submit historical sales information, and receive an AI-generated business analysis report.

The system uses Google Gemini AI to analyze the submitted sales data and generate a structured report based on the selected sales channel (Ground or Online).

The generated report is converted into a downloadable PDF document, allowing users to save and review their business insights.

✨ Key Features
🔐 User Authentication
User registration and login.
Secure password hashing using Bcrypt.
Unique token generation for registered users.
User information stored in MongoDB.
📈 AI-Powered Sales Analysis
Analyze historical sales data.
Calculate total, average, highest, and lowest sales.
Identify sales trends and patterns.
Evaluate sales consistency.
Generate future sales estimates for the requested forecast period.
🤖 AI Business Recommendations

Google Gemini AI generates a comprehensive business report containing 12 sections:

Executive Summary – Overview of current sales performance and future direction.
Historical Sales Analysis – Evaluation of historical sales performance.
Sales and Trend Analysis – Identification of increasing, decreasing, or stable sales trends.
Future Sales Forecast – Estimated sales for each requested future day.
Next Business Move – Recommended immediate business actions.
Inventory Recommendation – Inventory planning and stock management strategies.
Marketing Recommendation – Marketing, promotions, discounts, and customer engagement strategies.
Product Selling Strategy – Product positioning and sales improvement techniques.
Sales Communication / Speech – Professional customer communication and sales speech.
Body Language and Gestures – Recommendations for effective customer interaction.
Risk Analysis – Identification of forecasting and business-related risks.
Final Business Recommendation – Overall business conclusion and recommended next action.
🏪 Sales Channel Analysis

The application supports two sales channels:

Ground Sales: Focuses on physical store sales, customer interaction, inventory, in-store promotions, and salesperson behavior.
Online Sales: Focuses on online demand, digital marketing, online inventory, discounts, and customer engagement.

The AI generates recommendations based on the selected sales channel.

📄 PDF Report Generation
Automatically generates PDF reports.
Uses the ReportLab library.
Formats AI-generated analysis into a downloadable PDF.
Generates unique PDF filenames.
Provides a PDF download endpoint.
🗄️ Database Management
MongoDB integration using PyMongo.
Stores registered user information.
Stores historical sales data.
Saves generated AI sales forecast reports.
🛠️ Technologies Used
Technology	Purpose
Python	Backend programming
FastAPI	REST API development
MongoDB	Database management
PyMongo	MongoDB connectivity
Google Gemini AI	AI-powered sales analysis
Pydantic	Request data validation
Bcrypt	Password hashing
ReportLab	PDF generation
Python-dotenv	Environment variable management
UUID	Unique token and filename generation
🏗️ System Architecture

The application follows a backend API-based architecture.

text
              CLIENT APPLICATION
                     |
                     |
                     v
                FASTAPI
                     |
          +----------+----------+
          |                     |
          v                     v
    USER AUTHENTICATION    SALES ANALYSIS
          |                     |
          v                     v
       BCRYPT             PYDANTIC VALIDATION
          |                     |
          v                     v
       MONGODB             GEMINI AI API
                                |
                                v
                       BUSINESS ANALYSIS
                                |
                                v
                         REPORT GENERATION
                                |
                                v
                           REPORTLAB
                                |
                                v
                           PDF OUTPUT
                                |
                                v
                         DOWNLOAD PDF

📂 Project Structure
text
AI-Sales-Forecasting/
│
├── main.py
│
├── generated_pdfs/
│   └── Generated PDF reports
│
├── .env
│
├── .gitignore
│
├── requirements.txt
│
└── README.md


Note: This is a suggested project structure based on the provided Python code. Adjust filenames and folders to match your actual repository.

⚙️ Installation and Setup
1. Clone the Repository
bash
git clone https://github.com/YOUR_USERNAME/AI-Sales-Forecasting.git

2. Navigate to the Project Directory
bash
cd AI-Sales-Forecasting

3. Create a Virtual Environment
bash
python -m venv venv


Activate the virtual environment on Windows:

powershell
venv\Scripts\activate

4. Install Dependencies

Create a requirements.txt file containing:

text
fastapi
uvicorn
pydantic
pymongo
python-dotenv
bcrypt
google-genai
reportlab


Install the dependencies:

bash
pip install -r requirements.txt

5. Configure Environment Variables

Create a .env file in the project root.

Add your credentials:

env
my_URI=your_mongodb_connection_string
gemini_api_key=your_gemini_api_key


Replace the placeholder values with your actual MongoDB connection string and Google Gemini API key.

Important: Never upload your .env file or expose your API keys on GitHub.

6. Configure MongoDB

The application uses MongoDB with the following database and collections:

Database:

text
AI_Sales_Forecast


Collections:

text
Sales_Analyzer_Users
Sales_Forecasts


Ensure that your MongoDB server or MongoDB Atlas cluster is accessible.

7. Start the FastAPI Server

Assuming your Python file is named main.py, run:

bash
uvicorn main:app --reload


The application will run locally at:

text
http://127.0.0.1:8000

8. Access API Documentation

FastAPI automatically provides interactive API documentation.

Open:

text
http://127.0.0.1:8000/docs


You can explore and test the available API endpoints using Swagger UI.

🔗 API Endpoints
Method	Endpoint	Description
POST	/register	Register a new user
POST	/login	Authenticate an existing user
POST	/analyze_sales	Analyze sales data and generate a PDF report
GET	/download_pdf/{file_name}	Download an existing PDF report
1. User Registration

Endpoint:

http
POST /register


Registers a new user and stores the password as a Bcrypt hash.

2. User Login

Endpoint:

http
POST /login


Authenticates a user by verifying the submitted email and password.

3. Analyze Sales

Endpoint:

http
POST /analyze_sales


Accepts product information, sales channel, region, forecast duration, and historical sales records.

The API sends the sales information to Google Gemini AI, stores the generated report in MongoDB, and returns a downloadable PDF.

Request Structure:

json
{
  "product_name": "Laptop",
  "sales_type": "online",
  "region": "Kolkata",
  "forecast_days": 7,
  "sales": [
    {
      "date": "2026-01-01",
      "quantity": 10,
      "sales": 50000
    },
    {
      "date": "2026-01-02",
      "quantity": 12,
      "sales": 60000
    }
  ]
}

4. Download PDF

Endpoint:

http
GET /download_pdf/{file_name}


Downloads a previously generated PDF report using its filename.

📊 Sales Data Model

The application uses Pydantic models to validate incoming sales information.

Sales Model:

python
class Sales(BaseModel):
    date: str
    quantity: int
    sales: float


Request Data Model:

python
class RequestData(BaseModel):
    product_name: str
    sales_type: str
    region: str
    forecast_days: int
    sales: list[Sales]


These models define the expected structure of the sales analysis request.

🔮 Future Enhancements

The following features could further improve the application:

Interactive sales analytics dashboard.
Sales forecasting visualization using charts.
Historical forecast comparison.
User-specific report history.
Role-based authentication and authorization.
Improved PDF formatting with tables and charts.
Advanced forecasting models for comparison with AI-generated estimates.
Email delivery of generated reports.
Persistent PDF report management.
Improved input validation and API error handling.
🎯 Learning Outcomes

This project demonstrates practical implementation of:

REST API development using FastAPI.
Database integration using MongoDB.
Password hashing and authentication fundamentals.
Integration with Google Gemini AI.
Prompt engineering for structured business analysis.
Data validation using Pydantic.
PDF generation using ReportLab.
Environment variable management.
Backend development and API testing.
👨‍💻 Author

YOUR NAME

Python Developer | AI & Backend Development Enthusiast

GitHub: https://github.com/YOUR_USERNAME

📄 License

This project is intended for educational and development purposes. Add an appropriate open-source license if you want to permit reuse and redistribution.
