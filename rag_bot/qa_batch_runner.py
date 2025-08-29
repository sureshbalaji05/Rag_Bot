from rag_bot import RAGBot
import pandas as pd

# Load your document
with open("HR_Policy_Manual_2023.txt", "r", encoding="utf-8") as f:
    text = f.read()
chunks = [text[i:i+500] for i in range(0, len(text), 500)]

# Initialize bot
bot = RAGBot()
bot.add_document(chunks)

# 30 questions
questions = [
    "What is the objective of the HR Policy Manual at IIMA?",
    "How often does IIMA update or change its HR policies?",
    "What are the guiding rules if something is not covered in the HR manual?",
    "What is the process of recruitment at IIMA for managerial posts?",
    "How are interview panels constituted at IIMA?",
    "What documents must new employees submit during the joining process?",
    "How does IIMA handle medical examinations during hiring?",
    "What is the reimbursement policy for travel during interviews?",
    "What are some general dos and don’ts for employees at IIMA?",
    "How does IIMA handle cases of employee misconduct or loss of ID cards?",
    "What disciplinary actions can be taken for major misconduct?",
    "How does the appeal process work after a disciplinary action?",
    "What types of leave are available to employees at IIMA?",
    "How many days of casual leave can an employee take in a year?",
    "What is the policy on maternity and paternity leave?",
    "What happens if an employee needs to extend or cancel their leave?",
    "What medical facilities are available on campus for employees?",
    "How does IIMA reimburse consultancy fees or medical expenses?",
    "What insurance schemes are available for employees and their families?",
    "What is IIMA’s policy on domestic and international travel allowances?",
    "How does the relocation allowance work for new employees?",
    "What is the daily allowance policy when traveling without bills?",
    "How are performance appraisals conducted for managers?",
    "What is the promotion policy for Group B to Group A employees?",
    "How does IIMA support employee training and development?",
    "What welfare activities does IIMA organize for employees?",
    "What are the rules for occupying campus housing after retirement?",
    "What happens to an employee’s provident fund on resignation or retirement?",
    "How is gratuity calculated and paid at IIMA?",
    "How does the grievance redressal process work at IIMA?"
]

# Run all questions through the bot
data = []
for q in questions:
    a = bot.query(q)
    data.append({"Question": q, "Answer": a})

# Export to Excel
df = pd.DataFrame(data)
df.to_excel("HR_QA_Results.xlsx", index=False)

print("✅ Done! Saved answers to HR_QA_Results.xlsx")
