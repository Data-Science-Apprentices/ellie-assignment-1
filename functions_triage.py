# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 09:13:52 2025

@author: ellie
"""
#use the panda dataframe to organise and manipulate the data 
import pandas as pd

#this dictionary is for adding the patient data and assigning condition to name
pt_dictionary = {}

# defining which informtion is in the columns
columns = ['Patient Name', 'Condition', 'Triage Level']

# dataframe defined to display all patient data in their respective columns defined
pt_dataframe = pd.DataFrame(columns=columns)

#added this function later on to pause before going straight back to main commands so that data was easier to look at
def pause():
   
    input("\nPress Enter to return to the main menu...") # this makes the user press enter before starting main menu again


# this function determines the triage priority based on the patient's condition which is defined first before u add the patient so you know what triage level that new patient is
# the print it returns is the triage level
def check_priority(condition):
   
    condition = condition.lower() #converts all inputs to lower case so that e.g 'Sepsis' is read as 'sepsis' and still gets put into emergency

    #specific conditions assigned for emergency and urgent, everything else routine
    if "chest pain" in condition or "difficulty breathing" in condition or "numbness" in condition or "sepsis" in condition:
        return "Emergency"
    elif "fever" in condition or "infection" in condition or "reaction" in condition or "abdominal pain" in condition or "blood in urine" in condition or "mental health" in condition:
        return "High Priority"
    else:
        return "Routine"
    pause()
    

#this function adds a new patient to the system in both the dictionary and the dataframe
def add_patient():
    global pt_dataframe #have to have global so it doesnt exist only in this function and is a global variable for both scripts
    
    # get user input for new patient
    name = input("Enter patient's full name: ").strip()
    condition = input("Enter the condition or reason for visit: ").strip()

    # each key(name) links to their condition (value)
    pt_dictionary[name] = condition
    
    # determinining the triage level
    triage_level = check_priority(condition)

  
    new_patient = pd.DataFrame([[name, condition, triage_level]], columns=columns) # this explains each new patient is added to the data frame in the same columns as the main dataframe
    pt_dataframe = pd.concat([pt_dataframe, new_patient], ignore_index=True) # this adds the new patient dataframe to the main dataframe into the same columns and creates new index so no duplicate numbering

    print(f"\n ----- Patient '{name}' with condition '{condition}' added successfully to database.\n")
    pause()


def remove_patient():
    global pt_dataframe  #use and change the dataframe

    if not pt_dictionary:
        print("No patients to remove.\n") #cannot remove patients that are not in the dictionary
        pause()
        return

    name_to_remove = input("Enter the patient's full name to remove: ").strip() #user enters the name they want to remove

    if name_to_remove in pt_dictionary:
        # removing from the dictionary
        del pt_dictionary[name_to_remove]

        # looks at patient name column, checks which ones are not equal to one we want to remove, true = keeps those rows and resets index
        pt_dataframe = pt_dataframe[pt_dataframe['Patient Name'] != name_to_remove].reset_index(drop=True)

        print(f"\n ----- Patient '{name_to_remove}' has been removed from the system.\n")
    else:
        print(f"No patient named '{name_to_remove}' found in the system.\n")
    pause()


#this displays a list of all patients with their triage priorities for dictionary view 
def printing_dictionary():
  
    if not pt_dictionary: 
        print("No patients in the system yet.\n") # this will display if no patient info has been added yet
        return

    print("\n---- MEDICAL CENTRE TRIAGE LIST ----")
    for name, condition in pt_dictionary.items(): #looking up each patient in the database and printing info stored in the dictionary using the defined keys 
        priority = check_priority(condition)  # new variable defined as priority defined by the check_priority function being called
        print(f"Patient: {name}")
        print(f"Condition: {condition}")
        print(f"Triage Level: {priority}\n")
    pause()      

# this function then prints the dataframe view, sorted in priority
def printing_dataframe():
    print("---------------- DataFrame View ----------------")
    sorted_df = pt_dataframe.sort_values(by='Triage Level', ascending=True) #prints the patient info into assigned columns in alphabetical order
    print(sorted_df)
    print("------------------------------------------------")
    pause()
