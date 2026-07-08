#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 22:24:58 2026

@author: alissadinsmore
"""

# Represents a college student and computes tuition using conditional logic
class Student:
    # Constructor to initialize name, district code status, and enrolled hours
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        # Ensure code is converted to uppercase to prevent case matching bugs
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    # Method to calculate total tuition owed using conditional branching
    def compute_tuition(self):
        # Check if student resides within the physical district ('I')
        if self.district_code == 'I':
            rate_per_credit = 250.00  # Affordable standard in district rate
            
        # Catches all out of district codes (anything other than 'I')
        else:
            rate_per_credit = 500.00  # Higher out of district pricing tier
            
        # Multiply total credits by the chosen rate
        return self.enrolled_credits * rate_per_credit

# Create an in district student object
student1 = Student('Alice', 'Smith', 'I', 12)

# Create an out of district student object
student2 = Student('Bob', 'Jones', 'O', 15)

# Print out the finalized tuition values for both students to confirm logic works
print(f"{student1.first_name} {student1.last_name} (District: {student1.district_code}) - Tuition: ${student1.compute_tuition():,.2f}")
print(f"{student2.first_name} {student2.last_name} (District: {student2.district_code}) - Tuition: ${student2.compute_tuition():,.2f}")