# -*- coding: utf-8 -*-
"""
Created on Tue Nov  4 11:29:52 2025

@author: ellie
"""

#this is an interactive GP Surgery triage program 

#this program stores patient data in both a dictionary and a pandas dataframe
#staff can add patients, remove them, view triage priorities, and see the dataframe representation.

#importing my functions from different script
from functions_triage import add_patient, remove_patient, printing_dictionary, printing_dataframe


#this is the main function to control the startup view of the program.
def main():
   
    running_main = True

    while running_main == True:
        print ( "------------------------------------------------")
        print("Medical Centre Triage System")
        print("Please see system options:")
        print("1. Add a new patient")
        print("2. Remove an existing patient")
        print("3. View patient triage list")
        print("4. View patient dataframe")
        print("5. Exit program")

   
        
        # input the users choice
        user_choice = input("Enter your choice (1/2/3/4/5): ").strip() #this removes any spces that may break the code

#calls functions from my other script when corresponding option inputted
        if user_choice == '1':
            add_patient()
        elif user_choice == '2':  
            remove_patient()
        elif user_choice == '3':
            printing_dictionary()
        elif user_choice == '4':
            printing_dataframe()
        elif user_choice == '5':
            print("Thank you for using the program.")
            running_main = False  # set boolean to falso so the program ends
        else:
            print("Invalid input. Please enter option 1, 2, 3,4 or 5.")


#calling the main traige view function, actually starts the program
main()








