print("🧩 Welcome to the Riddler MCQ Challenge!")
score = 0
riddle_number = 1

riddle1 = "What has keys but can't open locks?",
options1 =["A. Piano", "B. Keyboard", "C. Map", "D. Locksmith"]
answer1 ="B"

print(f"\nRiddle {riddle_number}: {riddle1}")
for option in options1:
    print(option)
user_choice = input("Your answer (A/B/C/D): ").strip().upper()
if user_choice == answer1:
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The correct answer was: B. Keyboard")
riddle_number += 1

riddle2 = "What has hands but can't clap?"
options2 =["A. Clock", "B. Robot", "C. Glove", "D. Statue"]
answer2 ="A"

print(f"\nRiddle {riddle_number}: {riddle2}")
for option in options2:
    print(option)
user_choice = input("Your answer (A/B/C/D): ").strip().upper()
if user_choice == answer2:
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The correct answer was: A. Clock")
riddle_number += 1

riddle3 = "What can travel around the world while staying in the same corner?"
options3 =["A. Compass", "B. Stamp  ", "C. Satellite", "D. Postcard"]
answer3 ="B"

print(f"\nRiddle {riddle_number}: {riddle3}")
for option in options3:
    print(option)   
user_choice = input("Your answer (A/B/C/D): ").strip().upper()
if user_choice == answer3:
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The correct answer was: B. Stamp")
    
print(f"\n🎉 You scored {score} out of 3!")