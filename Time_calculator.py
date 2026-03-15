def add_time(start, duration, start_day=None):
    # Split start time into hour:minute and AM/PM
    parts = start.split()
    start_time = parts[0]  # "3:45"
    am_pm = parts[1]       # "PM"

    # Split hour and minute
    start_parts = start_time.split(":")
    hour = int(start_parts[0])
    minute = int(start_parts[1])

    # Split duration into hour and minute
    duration_parts = duration.split(":")
    duration_hour = int(duration_parts[0])
    duration_minute = int(duration_parts[1])

    # Add hours and minutes
    total_minute = minute + duration_minute
    extra_hour = total_minute // 60
    total_minute = total_minute % 60

    total_hour = hour + duration_hour + extra_hour

    # Convert start hour to 24-hour for easy AM/PM calculation
    if am_pm == "PM":
        total_hour += 12

    # Calculate days passed
    days_passed = total_hour // 24
    total_hour = total_hour % 24

    # Convert back to 12-hour format
    if total_hour == 0:
        display_hour = 12
        am_pm = "AM"
    elif total_hour < 12:
        display_hour = total_hour
        am_pm = "AM"
    elif total_hour == 12:
        display_hour = 12
        am_pm = "PM"
    else:
        display_hour = total_hour - 12
        am_pm = "PM"

    # Format minute with leading zero if needed
    display_minute = str(total_minute).rjust(2, "0")

    # Build new time string
    new_time = f"{display_hour}:{display_minute} {am_pm}"

    # Handling day of week 
    if start_day:
        days_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        start_index = days_list.index(start_day.capitalize())
        new_index = (start_index + days_passed) % 7
        new_day = days_list[new_index]
        new_time += f", {new_day}"

    # Handle next day / n days later
    if days_passed == 1:
        new_time += " (next day)"
    elif days_passed > 1:
        new_time += f" ({days_passed} days later)"

    return new_time


# Tests
print(add_time("3:45 PM", "2:30"))                  # 6:15 PM
print(add_time("11:43 AM", "00:20"))               # 12:03 PM
print(add_time("10:10 PM", "3:30"))                # 1:40 AM (next day)
print(add_time("11:43 PM", "24:20", "Tuesday"))    # 12:03 AM, Thursday (2 days later)
print(add_time("6:30 PM", "205:12"))               # 7:42 AM (9 days later)
print(add_time("11:30 AM", "2:32", "Monday"))      # 2:02 PM, Monday