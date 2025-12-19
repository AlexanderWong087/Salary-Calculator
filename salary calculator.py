import sys
def convert_to_am_pm(time):
    hour = int(time[:2])
    minute = int(time[2:])
    if hour == 0:
        return f"12:{minute:02d} AM"
    elif hour < 12:
        return f"{hour}:{minute:02d} AM"
    elif hour == 12:
        return f"12:{minute:02d} PM"
    else:
        return f"{hour - 12}:{minute:02d} PM"
def calculate_salary(category, start_time, end_time):
    position_details = {'M': (10, 30), 'T': (8, 25), 'J': (7, 10)}
    required_hours, rate = position_details[category]
    start_in_minutes = int(start_time[:2]) * 60 + int(start_time[2:])
    end_in_minutes = int(end_time[:2]) * 60 + int(end_time[2:])
    total_minutes_worked = end_in_minutes - start_in_minutes
    hours_worked=int(total_minutes_worked//60)
    minutes_worked=int(total_minutes_worked-60*hours_worked)
    if total_minutes_worked < 0:
        return "Error: Start time must be before end time."

    if hours_worked < required_hours:
        hourly_rate = rate * 0.8
        total_hours = total_minutes_worked / 60
        salary = total_hours * hourly_rate
    else:
        regular_pay = required_hours * rate
        overtime_minutes = total_minutes_worked - (required_hours * 60)
        overtime_pay = (overtime_minutes / 60) * (rate * 1.25)
        salary = regular_pay + overtime_pay

    return salary, hours_worked, minutes_worked
def main():
    category = input("Enter employee category (M for managerial, T for technical, J for janitorial): ").strip().upper()
    if category not in ['M', 'T', 'J']:
        print("Error: Invalid employee category.")
        return
    start_time = input("Enter start time (military format HHMM): ")
    end_time = input("Enter end time (military format HHMM): ")
    start_hour=int(start_time[0:2])
    end_hour=int(end_time[0:2])
    if int(start_time[2:4])>=60 or int(end_time[2:4])>=60:
        print('One or more of your time values is invalid. Please make sure that the minute value does not exceed 59. ')
        return
    elif (start_hour < 6) or (end_hour < 6) or (start_hour > 23) or (end_hour > 23):
        print("Error: Start and end times must be between 6:00 AM and midnight.")
        return
    elif not (start_time.isdigit() and end_time.isdigit() and len(start_time) == 4 and len(end_time) == 4):
        print("Error: Invalid time format. Please use military format HHMM.")
        return
    elif start_time >= end_time:
        print("Error: Start time must be before end time.")
        return
    start_hour, start_minute = int(start_time[:2]), int(start_time[2:])
    end_hour, end_minute = int(end_time[:2]), int(end_time[2:])
    start_in_minutes = start_hour * 60 + start_minute
    end_in_minutes = end_hour * 60 + end_minute
    salary, hours_worked,minutes_worked = calculate_salary(category, start_time, end_time)
    start_time_am_pm = convert_to_am_pm(start_time)
    end_time_am_pm = convert_to_am_pm(end_time)
    print("\nDaily Salary Report:")
    print(f"Employee Type: {'Managerial' if category == 'M' else 'Technical' if category == 'T' else 'Janitorial'}")
    print(f"Start Time: {start_time_am_pm}")
    print(f"End Time: {end_time_am_pm}")
    print(f"Total Hours Worked: {hours_worked:.2f} hours and {minutes_worked:.2f} minutes")
    print(f"Pay rates: {30 if category=='M' else 25 if category=='T' else 10 if category==J} for {hours_worked} hours")
    print(f"{30 if category=='M' else 25 if category=='T' else 10 if category==J} for {minutes_worked} minutes")
    print(f"Total Salary: ${salary:.2f}")
main()
