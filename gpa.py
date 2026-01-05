name = (input('Your name: '))
gpa = float(input('Your GPA: '))
credit_hours = int(input('Total credit hours: '))
deans_requirement = gpa >= 3.5 and credit_hours >= 12
more_gpa_needed = 3.5 - gpa
hours_needed = 12 - credit_hours
print(f'Name: {name}')
print(f'Meets Dean list: {deans_requirement}')
print(f'More GPA Needed:  {more_gpa_needed}')
print(f'More Credit Hours Needed:  {hours_needed}')