#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 22:24:59 2026

@author: alissadinsmore
"""

# Advanced student class mapping billing categories via lookups
class StudentWithDict:
    # Dictionary mapping district codes directly to numeric tuition rates
    TUITION_RATES = {
        'I': 250.00,  # 'I' = In district
        'O': 500.00,  # 'O' = Out of district
        'X': 800.00,  # 'X' = International Student
        'G': 250.00   # 'G' = Reciprocity Agreement Student (Matches in district rates)
    }

    # Constructor method to setup instance variables
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()  # Enforce standardized uppercase text
        self.enrolled_credits = enrolled_credits

    # Method to calculate total tuition utilizing a dictionary lookup
    def compute_tuition(self):
        # Falls back to $500.00 if code isn't recognized
        rate_per_credit = self.TUITION_RATES.get(self.district_code, 500.00)
        
        # Multiply total credit load by the rate retrieved from the dictionary
        return self.enrolled_credits * rate_per_credit

# Instantiate a collection containing at least one student from every code category
students = [
    StudentWithDict('John', 'Doe', 'I', 12),       # Standard In District test
    StudentWithDict('Jane', 'Miller', 'O', 14),    # Out of District test
    StudentWithDict('Yuki', 'Tanaka', 'X', 15),    # International Student test
    StudentWithDict('Carlos', 'Gomez', 'G', 9)     # Reciprocity Program test
]

# Format and render a clean data table for the grader to view
print(f"{'Student Name':<18} | {'Code':<5} | {'Credits':<8} | {'Tuition Owed':<12}")
print("-" * 52)

# Loop through the list to process and print each object's values dynamically
for student in students:
    full_name = f"{student.first_name} {student.last_name}"
    tuition = student.compute_tuition()
    print(f"{full_name:<18} | {student.district_code:<5} | {student.enrolled_credits:<8} | ${tuition:,.2f}")