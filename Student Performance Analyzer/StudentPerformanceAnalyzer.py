# STUDENT PERFORMANCE ANALYZER
# This program analyzes a student's academic performance using multiple lifestyle and academic factors.
# It uses rule-based scoring with explainable reasoning and input validation.

print("\n\033[1;45mSTUDENT PERFORMANCE ANALYZER\033[0m\n")

# INPUTS WITH VALIDATION LOOPS

# Study Hours
while True:
    try:
        studyhours = float(input("📘 For how many hours do you study daily? (0-24): "))
        if 0 <= studyhours <= 24:
            break
        else:
            print("❌ Invalid input. Study hours cannot be negative or more than 24.")
    except:
        print("❌ Invalid input. Please enter your study hours.")

# Sleep Hours
while True:
    try:
        sleephours = float(input("🛌 For how many hours do you sleep everyday? (0-24): "))
        if 0 <= sleephours <= 24:
            break
        else:
            print("❌ Invalid input. Sleep hours must be from 0 to 24.")
    except:
        print("❌ Invalid input.")

# Attendance
while True:
    try:
        attendance = float(input("📊 What is the percentage of your attendance? (0-100): "))
        if 0 <= attendance <= 100:
            break
        else:
            print("❌ Invalid input. Example:= 85 for 85% attendance.")
    except:
        print("❌ Invalid input. Enter a number from 0 to 100.")

# Screen Time
while True:
    try:
        screentime = float(input("📱 What is your daily non-academic screen time? (0-24): "))
        if 0 <= screentime <= 24:
            break
        else:
            print("❌ Invalid input. Minimum 0 hours and Maximum 24 hours.")
    except:
        print("❌ Invalid input.")

# Stress Level
while True:
    try:
        stress = int(input("😰 What is your stress level? (1-5): "))
        if 1 <= stress <= 5:
            break
        else:
            print("❌ Invalid input. 1 represents low stress and 5 represents high stress.")
    except:
        print("❌ Invalid input. Enter an integer from 1 to 5.")

# Revision Habit
while True:
    revision = input("📖 Do you revise the learned topics every week? (yes/no): ").lower()
    if revision in ["yes", "no"]:
        break
    else:
        print("❌ Invalid input. Please only enter 'yes' or 'no'.")

# SCORING LOGIC
# Each factor contributes to an overall performance score.

score = 0

# Study Hours
if studyhours >= 6:
    score += 3
elif studyhours >= 3:
    score += 2
else:
    score += 1

# Sleep Hours
if 6 <= sleephours <= 8:
    score += 3
elif 5 <= sleephours <= 6 or 8 < sleephours <= 9:
    score += 2
else:
    score +=1

# Attendance
if attendance >= 90:
    score += 3
elif attendance >= 75:
    score += 2
else:
    score += 1

# Screen Time
if screentime <=2:
    score += 3
elif screentime <= 4:
    score += 2
else:
    score +=1

# Stress Level
if stress <= 2:
    score += 3
elif stress <= 3:
    score += 2
else:
    score +=1

# Revision Habit
if revision == "yes":
    score +=5

# REASONING / EXPLAINABILITY
# Reasons are generated to explain why a particular performance outcome was produced.

reasons = []

# Study Hours Reasons
if studyhours >= 6:
    reasons.append("\033[0;32mVery high study hours\033[0m")
elif studyhours >= 3:
    reasons.append("\033[0;33mEnough study hours\033[0m")
else:
    reasons.append("\033[0;31mDoesn't study enough\033[0m")

# Sleep Hours Reasons
if 6 <= sleephours <= 8:
    reasons.append("\033[0;32mHealthy sleep routine\033[0m")
elif 5 <= sleephours <= 9:
    reasons.append("\033[0;33mGood sleep routine\033[0m")
else:
    reasons.append("\033[0;31mVery bad sleep routine\033[0m")

# Attendance Reasons
if attendance >= 90:
    reasons.append("\033[0;32mHigh attendance\033[0m")
elif attendance >= 75:
    reasons.append("\033[0;33mAverage attendance\033[0m")
else:
    reasons.append("\033[1;31mLow Attendance\033[0m")

# Screen time Reason
if screentime <= 2:
    reasons.append("\033[0;32mMinimal screen time\033[0m")
elif screentime <= 4:
    reasons.append("\033[0;33mAverage screen time\033[0m")
else:
    reasons.append("\033[0;31mUnhealthy screen time\033[0m")

# Stress Reason
if stress <= 2:
    reasons.append("\033[0;32mStress free mind\033[0m")
elif stress <=3:
    reasons.append("\033[0;33mA little stressed\033[0m")
else:
    reasons.append("\033[0;31mVery stressed\033[0m")

# Revision Reason
if revision.lower() == "yes":
    reasons.append("\033[0;32mHabit of weekly revision\033[0m")
else:
    reasons.append("\033[0;31mDoesn't revise topics every week\033[0m")

# FINAL OUTPUT

print("\n\033[1;44mPerformance Analysis:-\033[0m")
if score >= 17:
    print("This student's performance is excellent.")
elif score >= 13:
    print("This student's performance is average.")
else:
    print("This student's performance is very poor.")

print("\nTotal Score:", score)

print("\nReasons:")
for reason in reasons:
    print("👉🏻", reason)