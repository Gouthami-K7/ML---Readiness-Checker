# ------------------------------------------------------------------------------
# ------------------------------------------------------------------------------ 
# ML READINESS CHECKER
# ------------------------------------------------------------------------------
# ------------------------------------------------------------------------------

# ---Step 1: Collect The Input---
Name = input("Enter Your Name: ")
Age = int(input("Enter your Age: "))
Math_Score= int( input("Enter Your Math Score (1/10): "))
Python_Days = int(input("Enter how many days you spents on python: "))
Study_Hours = int(input("Enter the number of Hours you study per day: "))
Projects = int(input("Enter the Number of Projects You Did: "))
know_pandas = input("Enter (YES / No) if you know Pandas: ")
know_numpy = input("Enter (YES / No) if you know numpy: ")

# ---Step 2: Math Operations---
pandas_Score = 10 if know_pandas == " YES " else 0
numpy_Score = 10 if know_numpy=="YES" else 0

python_pts = min(Python_Days*2 , 25)
math_pts= Math_Score * 2
study_pts     = min(Study_Hours * 5, 20)
project_pts   = min(Projects * 5, 25)  

total_score = pandas_Score + numpy_Score + python_pts + math_pts + study_pts + project_pts
percentage = (total_score / 100)*100
weekly_Hours = Study_Hours * 7

# ---Step 3: Logical Statements---

# Readiness Level
if total_score >= 80:
    level   = "READY FOR ML"
    verdict = "You're well prepared. Jump into Phase 1 now!"
    emoji   = "🔥"
elif total_score >= 60:
    level   = "ALMOST THERE"
    verdict = "Strong foundation. Fill a few gaps and you're set."
    emoji   = "💪"
elif total_score >= 40:
    level   = "IN PROGRESS"
    verdict = "Good start! Keep building — consistency is key."
    emoji   = "📈"
else:
    level   = "JUST STARTING"
    verdict = "Everyone starts here. Commit 3hrs/day and you'll get there."
    emoji   = "🌱"

# Math Feedback 
if Math_Score > 9 :
  math_feedback= "Good - Your math base will make ML understand more easily "
elif Math_Score > 5:
  math_feedback= "Need to work on Math and Calculus"
else :
  math_feedback= "Start From Scrath"

# Study Habit Feedback
if Study_Hours > 4 :
  Study_Habit= "Excellent Dedication : Near to the Goal"
elif Study_Hours > 2:
  Study_Habit= "Good Start : work for extra hours for good progress"
else :
  Study_Habit = "Start with 1hr/ day atleast from today "

# Project Feedback 
if Projects> 15 :
  real_Exp= "Great Progress . Work on git and Your Portfolio "
elif Projects > 8 :
  real_Exp= "Good pace.Work More on Projects "
else : 
  real_Exp = "Have to start projects for real time project experience"

# Library Status

pandas_status = "Unlocked" if know_pandas =="YES" else "Pending - start today"
numpy_status = "Unlocked" if know_numpy =="YES" else "Pending - start today"

print (f"""
╔══════════════════════════════════════════════════╗
   ML READINESS REPORT — {Name.upper()}
╠══════════════════════════════════════════════════╣

  Age          : {Age}  
  Status       : {level}  [{emoji}]

╠══════════════════════════════════════════════════╣
  SCORE BREAKDOWN
╠══════════════════════════════════════════════════╣

  Python practice  : {python_pts}/25 pts   ({Python_Days} days logged)
  Math comfort     : {math_pts}/20 pts   (rated {Math_Score}/10)
  Study habit      : {study_pts:.0f}/20 pts   ({Study_Hours}h/day → {weekly_Hours:.0f}h/week)
  Projects built   : {project_pts}/15 pts   ({Projects} project(s))
  NumPy            : {numpy_Score}/10 pts   [{numpy_status}]
  Pandas           : {pandas_Score}/10 pts   [{pandas_status}]
                  
                   
  TOTAL SCORE      : {total_score}/100   ({percentage:.0f}%)

╠══════════════════════════════════════════════════╣
  PERSONALISED FEEDBACK
╠══════════════════════════════════════════════════╣

  Math     → {math_feedback}
  Habit    → {Study_Habit}
  Projects → {real_Exp}

╠══════════════════════════════════════════════════╣
  VERDICT
╠══════════════════════════════════════════════════╣

  {verdict}

╚══════════════════════════════════════════════════╝
       

""")


