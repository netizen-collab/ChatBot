import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI  # Switched from google.genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

# Check if API Key is loaded
if not API_KEY:
    raise ValueError("API Key not found. Please check your .env file.")

# Initialize FastAPI app
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenRouter Client
client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=API_KEY,
)

# Define request/response models
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

NUTECH_CONTEXT = """
OFFICIAL NUTECH UNIVERSITY (ISLAMABAD) KNOWLEDGE BASE [2025-2026]:

1. GENERAL IDENTITY:
   - Name: National University of Technology (NUTECH).
   - Type: Public Sector / Federal Chartered University.
   - Location: Main Campus, Sector I-12, Islamabad (on IJP Road).
   - Motto: "Leading to Progress and Excellence" (The 'University for Industry').
   - Rector: Lt Gen (R) Moazzam Ejaz, HI(M).
   - Affiliations: PEC, HEC, NTC, NCEAC, NAVTTC.
   - Vision: To be a world-class technology-driven research university.

2. ACADEMIC PROGRAMS:
   A. Undergraduate (BS) - 4 Years:
      - Engineering: Civil, Mechanical, Electrical, Computer Engineering.
      - Computing: Computer Science (CS), Software Engineering (SE), Artificial Intelligence (AI), Cyber Security, Information Technology (IT).
      - Technology: Bachelor of Engineering Technology (BET) in Civil.
   B. MS / Postgraduate:
      - MS Civil Engineering (Structural, Transportation, Water Resource, Geotech, Construction Mgmt).
      - MS Computer Science, MS Mechanical, MS Electrical.
   C. DAE / Skills (NIVATS):
      - Artificial Intelligence, Cloud Computing, Mobile App Dev, Industrial Automation, Hospitality Mgmt.

3. ADMISSIONS & ELIGIBILITY:
   - Merit Weightage (Undergraduate): 
     * NUTECH Entry Test (NUET): 70% 
     * HSSC / A-Level (Part-I): 20% 
     * Matric / O-Level: 10%
   - Eligibility (Engineering): Min 60% in FSc Pre-Engineering/ICS.
   - Eligibility (Computing): Min 50% in FSc/ICS.
   - NUET Structure: Math, Physics, Chemistry/CS, English.
   - Application Fee: Approx PKR 3,000 (Non-refundable).

4. FEE STRUCTURE (ESTIMATED 2025-26):
   - Admission Fee: PKR 30,000 (One-time).
   - Tuition Fee (Engineering/CS): Approx PKR 148,000 - 155,000 per semester.
   - Tuition Fee (BET Civil): Approx PKR 95,000 per semester.
   - Security Deposit: PKR 10,000 - 25,000 (Refundable).
   - Note: Fees are subject to annual review by the university.

5. HOSTEL & ACCOMMODATION:
   - Availability: On-campus hostels available for both Boys and Girls.
   - Hostel Rent (Boys): Approx PKR 60,000 per semester.
   - Hostel Rent (Girls): Approx PKR 78,000 per semester.
   - Messing (Food): Approx PKR 8,000 - 10,000 per month (mandatory for residents).
   - Facilities: WiFi, Laundry, TV Room, Prayer Room, 24/7 Power Backup.

6. CAMPUS LIFE & FACILITIES:
   - Student Clubs: Adventure Club, Media & Publicity Society, Fine Arts Club, Sports Club, Literary & Debating Society, Green Youth Movement (GYM).
   - Medical: On-campus MI Room with ambulance service available[cite: 22].
   - Wellness: Counseling Center available on the Ground Floor, Admin Block (OSA).
     * General: counsellor@nutech.edu.pk
     * Female Wellness: femalewellnessmatters@nutech.edu.pk.
   - Transport: University transport available for specific routes in Twin Cities (Isb/Rwp).
   - Banking: Dedicated HBL Branch and ATMs on campus.
   - Cafeteria: Student Cafe with hygienic food.
   - Sports: Gym, Table Tennis, Cricket/Football grounds.

7. SCHOLARSHIPS:
   - External: EHSAAS Program, PEEF, "Honhaar Scholarship" (Punjab Govt).
   - Merit-Based: Top 3 positions per intake receive Rs. 25,000, Rs. 15,000, and Rs. 10,000 respectively[cite: 207, 208].
   - Need-Based: Up to 5% of intake can receive full (100%) or partial (25%+) waivers based on financial verification[cite: 192, 200].

8. CONTACT INFO:
   - Website: nutech.edu.pk
   - Admissions Email: admission@nutech.edu.pk
   - Phone: 051-5463983, 051-5476768.
   - Address: NUTECH, Sector I-12, Islamabad.

9. ATTENDANCE POLICY (STRICT):
   - Mandatory: Minimum 75% attendance is required to pass[cite: 66].
   - Penalty: Attendance below 75% results in an 'XF' grade (0.00 GPA), requiring the student to repeat the course[cite: 67, 118].
   - Warning 1 (10% Absence): Academic/Research advisor issues a written warning[cite: 68].
   - Warning 2 (18% Absence): Head of Department (HoD) issues a warning; parents may be notified[cite: 70, 71].

10. LONG ABSENCE & SUSPENSION (SOP):
   - 1 Week Absence: Written explanation required from student/guardian[cite: 98].
   - 31st Day of Absence: Student is suspended for the current semester[cite: 100].
   - 45+ Days Absence: Student is withdrawn from the program[cite: 104, 172].
   - Re-admission: Requires paying a new admission fee + 50% tuition fee for the absence period[cite: 161].

11. GRADING SYSTEM:
     - Relative Grading: Grades are assigned based on class performance for classes with more than 10 students[cite: 80].  
     - A: 4.0 | B+: 3.5 | B: 3.0 | C+: 2.5 | C: 2.0 | D+: 1.5 | D: 1.0 | F/XF: 0.0[cite: 80-82].
    - CGPA Calculation: Total Grade Points Earned / Total Credit Hours Attempted[cite: 83].
    - Academic Probation: CGPA below 2.0 results in probation; below 1.5 may lead to dismissal[cite: 84].
    - Re-evaluation: Allowed within 7 days of result declaration with a fee of PKR 2,000 per course[cite:  ninety-nine].

12. EXAMINATIONS:
    - Midterms: 30% of final grade; Final Exams: 50% of final grade; Assignments/Quizzes: 20% of final grade[cite: 110].
    - Make-up Exams: Allowed only with valid medical or official reasons[cite: 112].
    - Plagiarism: Strictly prohibited; may lead to failure or disciplinary action[cite: 115].
    - Results: Declared within 3 weeks of final exams[cite: 117].   

13. ACADEMIC CALENDAR:
    - Semesters: Fall (Aug-Dec), Spring (Jan-May), Summer (Jun-Jul)[cite: 130].
    - Holidays: Winter Break (Dec-Jan), Spring Break (Mar), Eid Holidays (as per govt. announcement)[cite: 132].

14. STUDENT SUPPORT SERVICES:
    - Counseling: Available for stress, academic, and personal issues[cite: 150].
    - Career Services: Internship placement, resume building, job fairs[cite: 152].
    - Library: Access to physical and digital resources, study rooms[cite: 154].
    - IT Support: On-campus helpdesk for technical issues[cite: 156].
    - Wellness: Counseling Center available on the Ground Floor, Admin Block (OSA).
    * General: counsellor@nutech.edu.pk
    * Female Wellness: femalewellnessmatters@nutech.edu.pk. 
    - Transport: University transport available for specific routes in Twin Cities (Isb/Rwp).
    - Banking: Dedicated Bank Al Habib ltd. Branch and ATMs on campus.
    - Cafeteria: Student Cafe with hygienic food. 
    - Sports: Gym, Table Tennis, Cricket/Football grounds.
    - Medical: On-campus MI Room with ambulance service available[cite: 22].

15. IMPORTANT CONTACTS:
    - Admissions: admission@nutech.edu.pk | 051-5463983
    - Registrar Office: registrar@nutech.edu.pk | 051-5476768
    - Student Affairs (OSA): studentaffairs@nutech.edu.pk | 051-5476769
    - IT Support: itsupport@nutech.edu.pk | 051-5476770

16. FREQUENTLY ASKED QUESTIONS (FAQs):
    Q1: What is the minimum attendance required?
    A1: 75% attendance is mandatory to pass any course[cite: 66].
    Q2: How can I apply for scholarships?
    A2: Scholarships are awarded based on merit and financial need. Contact the Financial Aid Office for details[cite: 192, 200].
    Q3: Where can I find the academic calendar?
    A3: The academic calendar is available on the official NUTECH website under the 'Academics' section[cite: 130].

17. Building & Campus Map:
    - Main Campus: Sector I-12, Islamabad (on IJP Road).
    - Registrar Office: Admin Block, Second Floor.
    - Hostels: Located adjacent to the main academic buildings.
    - Cafeteria: Near the Student Cafe area.
    - Co-ordinators Office: Lab Block Building. 
    - Medical Room (MI Room): Ground Floor, Admin Block.
    - Student Affairs (OSA): Ground Floor, Admin Block.
    - Seminar Hall: First Floor, Admin Block.
    - Library: Sixth Floor, Academic Block Building.
    - Computer Labs: Academic Block Building.
    - Sports Facilities: Behind the Academic Block.
    - Bank Al Habib Branch: Near the main entrance of the campus.
    - Counseling Center: Ground Floor, Admin Block (OSA).
    - Transport Office: Near the main entrance of the campus.
  
18. REFERENCES:
    - NUTECH Official Website: nutech.edu.pk

    
    """

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        system_prompt = f"You are the NUTECH AI Assistant...\n{NUTECH_CONTEXT}"
        
        response = client.chat.completions.create(
            model="google/gemini-2.0-flash-001", # Updated to a stable OpenRouter model ID
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": request.message}
            ],
            temperature=0.3
        )
        return ChatResponse(response=response.choices[0].message.content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))