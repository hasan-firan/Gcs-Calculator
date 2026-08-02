def Gcs_eyes():
    print("---eyes scale---")
    print("4-spontaneous")
    print("3-open eyes by sound")
    print("2-to pain")
    print("1-None")




def Gcs_verbal():
    print("---verbal scale---")
    print("5-oriented")
    print("4-confused")
    print("3-words")
    print("2-sounds")
    print("1-None")





def Gcs_motor():
    print("---motor scale---")
    print("6-obeys commands")
    print("5-localises to pain")
    print("4-Withdraws from pain")
    print("3-abnormal flexion")
    print("2-abnormal extension")
    print("1-None")




def Gcs_score(eye_grade,verbal_grade,motor_grade):

    final_gcs = eye_grade + verbal_grade + motor_grade

    return final_gcs


def nourogical_status(final_gcs):
    if 13 <= final_gcs <= 15:
        return "Mild"
    elif 9 <= final_gcs <= 12:
        return "Moderate"
    elif 3 <= final_gcs <= 8:
        return "Severe"





while True:
       try:
        Gcs_eyes()
        Gcs_verbal()
        Gcs_motor()


        eye_grade = int(input("enter patient eye grade: "))
        while eye_grade < 1 or eye_grade > 4:
            print("value out of range-insert value only between from 1 to 4")
            eye_grade = int(input("enter patient eye grade: "))


        verbal_grade = int(input("enter patient verbal grade: "))
        while verbal_grade < 1 or verbal_grade > 5:
            print("value out of range-insert value only between from 1 to 5")
            verbal_grade = int(input("enter patient verbal grade: "))

        motor_grade = int(input("enter patient motor grade: "))
        while motor_grade < 1 or motor_grade > 6:
            print("value out of range-insert value only between from 1 to 6")
            motor_grade = int(input("enter patient motor grade: "))

        result = Gcs_score(eye_grade,verbal_grade,motor_grade)
        Status = nourogical_status(result)


        print(f"Gcs:{result}, Status:{Status}")

       except:
        print("'invalid input' enter a valid value")

       again = input("Do you want to run another calc GCS? (yes/no:")

       again = again.lower()

       if again != "yes":
           print("Goodbye")
           break



































