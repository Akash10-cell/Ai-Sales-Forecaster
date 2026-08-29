from pydantic import BaseModel
import os
from uuid import uuid4
import uuid
from pymongo import MongoClient    # type: ignore
from fastapi import FastAPI
from fastapi.responses import FileResponse
from reportlab.lib.pagesizes import A4 # type: ignore
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer) # type: ignore
from reportlab.lib.styles import getSampleStyleSheet # type: ignore
from dotenv import load_dotenv
import bcrypt # type: ignore
from google import genai


load_dotenv()  # Load environment variables from .env file
app = FastAPI()


Mongo_URI ="os.getenv('my_URI')"  # Retrieve the MongoDB URI from environment variables
client = MongoClient(Mongo_URI)    #to connect to the MongoDB server using the provided URI
print("MongoDB connection established successfully!")

db = client["AI_Sales_Forecast"]    # create or access the database named "AI_Sales_Forecast"

students = db["Sales_Analyzer_Users"]  # create or access the collection named "Sales_Analyzer_Users"

sales_forecasts = db["Sales_Forecasts"]


@app.post("/register")                       # Define a POST endpoint for student registration
def register_student(student: dict):
    password  = student["password"]
    password_bytes = password.encode("utf-8")                          # Convert the password to bytes
    hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt())  # Hash the password using bcrypt
    student["password"] = hashed_password.decode("utf-8")              # Store the hashed password in the student dictionary
    token = str(uuid.uuid4())                                          # Generate a unique token using uuid4
    student["token"] = token                                           # Add the token to the student dictionary
    result = students.insert_one(student)                              # Insert the student data into the "students" collection
    return {
        "status": "True",
        "message": "Student registered successfully",
        "inserted_id": str(result.inserted_id),
        "token": token                                                  # Return the generated token in the response
    }

@app.post("/login")
def login_student(student: dict):
    email=student["email"]
    password=student["password"]
    existing_student=students.find_one({
        "email":email
        })
    if existing_student is None:
        return {
            "status": False,
            "message": "Invalid email!!"
        }
    # password entered by user
    password_bytes=password.encode('utf-8')
    # password stored in Mongodb
    stored_password=existing_student["password"].encode("utf-8")
    # Compare entered password with stored bcrypt hash
    password_correct=bcrypt.checkpw(
        password_bytes,
        stored_password
        )
    if not password_correct:
        return{
            "status":False,
            "message":"Invalid password!!"
        }
    return{
        "status": True,
        "message": "Login successful",
        "student_id": str(existing_student["_id"]),
        "email": existing_student["email"],
        "token": existing_student["token"]
    }

client = genai.Client(api_key=os.getenv("gemini_api_key"))

PDF_FOLDER = "generated_pdfs"
os.makedirs(PDF_FOLDER, exist_ok=True)

class Sales(BaseModel):
    date:str
    quantity:int
    sales:float

class RequestData(BaseModel):
    product_name: str
    sales_type: str
    region:str
    forecast_days: int
    sales: list[Sales]

@app.post("/analyze_sales")
def analyze_sales(data: RequestData):

    prompt = f"""
You are an expert Sales Forecasting Analyst, Business Consultant,
Sales Strategist, and Professional Communication Coach.

Your task is to analyze the user's sales data and create a
professional, detailed, practical, and easy-to-understand
SALES FORECAST & BUSINESS ACTION REPORT.

Use ONLY the information provided by the user.
Do not invent historical data, customer information, revenue,
market statistics, product specifications, or business facts.


--------------------------------------------------
INPUT DATA
--------------------------------------------------

Product Name:
{data.product_name}

Sales Type:
{data.sales_type}

Forecast Period:
{data.forecast_days} days

Historical Sales Data:
{data.sales}

--------------------------------------------------
REPORT REQUIREMENTS
--------------------------------------------------

Create the report using EXACTLY the following sections.

1. EXECUTIVE SUMMARY
--------------------
Provide a concise overview of:

- Current sales performance
- Overall sales direction
- Important observations
- Expected future sales direction
- Most important business conclusion

Keep this section short and decision-oriented.


2. HISTORICAL SALES ANALYSIS
----------------------------
Analyze the historical sales data provided by the user.

Discuss:

- Total sales
- Average sales
- Highest sales
- Lowest sales
- Sales consistency
- Important changes in sales
- Significant patterns
- Strong and weak sales periods

Do not calculate or mention values that cannot be derived
from the provided data.


3. SALES AND TREND ANALYSIS
---------------------------
Analyze the overall sales trend.

Explain:

- Whether sales are increasing, decreasing, or relatively stable
- The strength of the trend
- Important sales patterns
- Possible reasons ONLY when supported by the provided data
- Important observations that may affect future sales

Clearly distinguish observations from assumptions.


4. FUTURE SALES FORECAST
------------------------
Provide an estimated sales forecast for EVERY requested
future day.

Use this format:

Date | Estimated Sales

Also provide:

- Total estimated sales for the forecast period
- Overall expected direction
- Important forecast observations

IMPORTANT:
Future sales are estimates, not guaranteed results.

Do not present estimates as confirmed facts.


5. NEXT BUSINESS MOVE
---------------------
Identify the most important action the business should
consider taking next.

Provide:

- Immediate action
- Reason for the action
- Expected benefit
- Priority level

Keep the recommendation practical and directly connected
to the sales analysis.


6. INVENTORY RECOMMENDATION
---------------------------
Analyze the expected demand and provide an inventory strategy.

Discuss:

- Whether inventory should be increased, maintained,
  or carefully controlled
- Possible stock-out risk
- Possible overstock risk
- Recommended inventory approach

Do not invent an exact stock quantity unless the provided
data supports such a calculation.


7. MARKETING RECOMMENDATION
---------------------------
Provide practical marketing recommendations based on
the sales pattern.

Discuss:

- Promotional strategy
- Discount strategy
- Customer targeting
- Timing of promotions
- Product visibility
- Recommended marketing action

Do not invent customer demographics that were not provided.


8. PRODUCT SELLING STRATEGY
---------------------------
Explain how the business should sell the product more
effectively.

Include:

- Product positioning
- Key selling points based on available information
- Customer approach
- Recommended offer or promotion if appropriate
- Ways to improve conversion
- Practical selling strategy


9. SALES COMMUNICATION / SPEECH
--------------------------------
Create a short, professional, natural sales speech that
a salesperson can use when talking to a customer.

The speech should:

- Introduce the product naturally
- Explain its value
- Create customer interest
- Handle the customer's possible concern
- Encourage the customer to consider purchasing

Do NOT make unsupported claims about the product.

Also provide:

Customer Communication Tips:
- What to emphasize
- What to avoid
- How to respond professionally


10. BODY LANGUAGE AND GESTURES
------------------------------
Provide practical recommendations for a salesperson's
body language while presenting the product.

Include:

- Eye contact
- Facial expression
- Posture
- Hand gestures
- Voice tone
- Speaking speed
- Listening behavior
- Customer distance/personal space
- Confidence

Give practical examples of what the salesperson SHOULD
and SHOULD NOT do.

Keep these recommendations professional and appropriate
for normal customer interaction.


11. RISK ANALYSIS
-----------------
Identify important risks associated with the sales
forecast and business recommendations.

Include:

- Forecast uncertainty
- Demand risk
- Inventory risk
- Sales decline risk
- Marketing risk
- Data limitations
- Other risks supported by the provided information

Clearly state when a risk is only a possibility.


12. FINAL BUSINESS RECOMMENDATION
---------------------------------
Provide a final professional conclusion.

Include:

- Current business situation
- Expected sales direction
- Most important opportunity
- Most important risk
- Recommended immediate action
- Recommended short-term strategy

End with a clear statement:

"Recommended Next Action: ..."


--------------------------------------------------
SALES CHANNEL RULES
--------------------------------------------------

The selected sales channel is:

{data.sales_type}

If the sales type is "ground":

Focus the analysis on:

- Physical store sales
- Customer interaction
- Store inventory
- Customer footfall if provided
- In-store promotions
- Salesperson behavior
- Local/physical selling strategy


If the sales type is "online":

Focus the analysis on:

- Online demand
- Digital marketing
- Online inventory
- Discounts and offers
- Customer engagement
- Website/app sales if provided
- Online selling strategy


IMPORTANT:
Analyze ONLY the selected sales channel.

Do not assume that ground-level and online sales are
the same.

Do not create information about another channel.


--------------------------------------------------
IMPORTANT RULES
--------------------------------------------------

1. Use ONLY the information supplied by the user.

2. Do NOT invent historical sales.

3. Do NOT invent product features.

4. Do NOT invent customer information.

5. Do NOT invent market statistics.

6. Do NOT present assumptions as facts.

7. Clearly identify future sales as ESTIMATES.

8. Keep numerical values consistent with the supplied data.

9. If information is unavailable, write:
   "Not available from the provided data."

10. Recommendations must be practical and connected
    to the analysis.

11. Use professional business language.

12. Avoid unnecessary repetition.

13. Make the report useful for an actual business
    decision-maker.

14. Keep the report structured with clear headings
    and bullet points.

15. Do not include programming code.

16. Do not explain how you generated the report.

17. Return ONLY the final report content.

--------------------------------------------------
FINAL REPORT ORDER
--------------------------------------------------

EXECUTIVE SUMMARY

HISTORICAL SALES ANALYSIS

SALES AND TREND ANALYSIS

FUTURE SALES FORECAST

NEXT BUSINESS MOVE

INVENTORY RECOMMENDATION

MARKETING RECOMMENDATION

PRODUCT SELLING STRATEGY

SALES COMMUNICATION / SPEECH

BODY LANGUAGE AND GESTURES

RISK ANALYSIS

FINAL BUSINESS RECOMMENDATION
"""
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents = prompt
)
    sales_forecast = response.text

    sales_forecasts.insert_one({
    "product_name": data.product_name,
    "sales_type": data.sales_type,
    "region": data.region,
    "forecast_days": data.forecast_days,
    "historical_sales": [sale.dict() for sale in data.sales],
    "forecast_report": sales_forecast
})


    file_name=os.path.join(                                             
            PDF_FOLDER,
            f"Ai_Sales_Forecast_{uuid4().hex}.pdf"
        )

    pdf=SimpleDocTemplate(
            file_name,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50
    
        )

    styles= getSampleStyleSheet() 
    sales_analyzer=[] 
    sales_analyzer.append(
            Paragraph(
                "AI-Sales_Forecast",
                styles["Title"]
            )
        )
    
    sales_analyzer.append(
         
            Spacer(1,20)
        )
    
    for line in sales_forecast.split("\n"):               #type: ignore
    
        line=line.strip()  

        if not line:
            sales_analyzer.append(
                Spacer(1,10) # vertical space
                )
            continue
            # Add text
        sales_analyzer.append(
                Paragraph(
                    line,
                    styles["BodyText"]
                )
            )
    
        sales_analyzer.append(
            Spacer(1,6)
            )
    
    pdf.build(sales_analyzer)
    
    return FileResponse(
            file_name,
            media_type="application/pdf",
            filename=os.path.basename(file_name)
        )
@app.get("/download_pdf/{file_name}")
def download_pdf(file_name: str):
    file_path = os.path.join(PDF_FOLDER, file_name)
    if os.path.exists(file_path):
        return FileResponse(
            file_path,
            media_type="application/pdf",
            filename=file_name
        )
    else:
        return {"error": "File not found."}