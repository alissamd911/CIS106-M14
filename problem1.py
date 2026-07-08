#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 22:23:40 2026

@author: alissadinsmore
"""

# Represents an employee, manages their basic info, and calculates bonuses
class Employee:
    # Constructor method to initialize the employee attributes
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    # Method to format and return the full name of the employee
    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    # Computes the employee's bonus based on a passed in rate
    def calculate_bonus(self, bonus_rate):
        # Multiply pay by the bonus decimal rate
        return self.pay * bonus_rate

# Instantiate employee objects exactly as shown in the video
emp_1 = Employee('Corey', 'Schafer', 50000)

# Display basic information to verify the instantiation works properly
print(f"Employee: {emp_1.fullname()}")
print(f"Email: {emp_1.email}")

# Define a sample bonus rate and execute the new bonus method
bonus_rate = 0.10  # Equivalent to a 10% bonus
bonus_amount = emp_1.calculate_bonus(bonus_rate)

# Display the finalized results with currency formatting
print(f"Salary: ${emp_1.pay:,}")
print(f"Bonus Rate: {bonus_rate * 100}%")
print(f"Calculated Bonus: ${bonus_amount:,.2f}")