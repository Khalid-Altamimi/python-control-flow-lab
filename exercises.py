def check_letter():
    letter = input("enter a letter (a-z): ")

    if len(letter) != 1 or not letter.isalpha():
         print("invalid input. please enter a single alphabetical letter")
         return
    
    letter_lower = letter.lower()

    if letter_lower in "aeiou":
         print(f"the letter {letter} is a vowel")
    else:
         print(f"the letter {letter} is a consonant")


#-------------------------
def check_voting_eligibility():
     age_input = input("please enter your age:")
     
     try:
          age = int(age_input)
     except ValueError:
          print("invalid input. please enter a valid number for age")
          return
     
     if age <0:
          print("age cannot be negative")
          return
     
     voting_age =18

     if age >=voting_age:
          print("you are eligible to vote")
     else:
          print("you are not eligible to vote yet")


#---------------------------------------

def calculate_dog_years():
     age_input = input("input a dog's age:")

     try:
          dog_age = int(age_input)
     except ValueError:
          print("invalid input. please enter a whole number for the dog's age")
          return
     
     if dog_age <0:
          print("age connot be negative")
          return
     
     if dog_age <=2:
          dog_years = dog_age *10
     else:
          dog_years = 2 * 10 + (dog_age - 2) * 7

          print(f"the dog's age in dog years is {dog_years}")

#---------------------------------

def weather_advice():
     is_cold = input("is it cold? (yes/no):").strip().lower()
     is_raining = input("is it raining? (yes/no):").strip().lower()

     if is_cold not in ("yes" , "no") or is_raining not in ("yes", "no"):
          print("invalid input. please answer with 'yes' or 'no' .")
          return
     
     cold = is_cold == "yes"
     raining = is_raining == "yes"

     if cold and raining:
          print("wear a waterproof coat")
     elif cold and not raining:
          print("wear a warm coat")
     elif not cold and raining:
          print("carry an umbrella")
     else:
          print("wear light clothing")


#------------------------------

def determine_season():
     month = input("enter the month of the year(e.g., Jan,Feb): ").strip().title()
     day_input = input("enter the day of the month")
     
     try:
        day = int(day_input)
     except ValueError:
        print("invalid day. please enter a number")
        return
     
     if day < 1 or day > 31:
        print("day must be between 1 and 31")
        return
     

     valid_months = (
          "Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
     )

     if month not in valid_months:
          print("invalid month format. please use three-letter month names like 'Jan'.")
          return
     

     if ((month == "Dec" and day >= 21) or
        (month in ("Jan", "Feb")) or
        (month == "Mar" and day <= 19)):
          season = "Winter"

     elif ((month == "Mar" and day >= 20) or
         (month in ("Apr", "May")) or
         (month == "Jun" and day <= 20)):
      season = "Spring"

     elif ((month == "Jun" and day >= 21) or
         (month in ("Jul", "Aug")) or
         (month == "Sep" and day <= 21)):
      season = "Summer"

     else:
          season = "Fall"


     print(f"{month} {day} is in {season}.")


check_letter()
check_voting_eligibility()
calculate_dog_years()
weather_advice()
determine_season()








          