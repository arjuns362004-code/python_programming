day = input("Enter the day: ").strip().upper()
attendees = int(input("Enter the attendees: "))

def classifySuccessOfParty(day, attendees):

    weekdays = ["MON", "TUE", "WED", "THU"]
    weekends = ["FRI", "SAT", "SUN"]

    if day not in weekdays and day not in weekends:
        return "INVALID DAY"

    if attendees < 0:
        return "INVALID ATTENDEES"

    if day in weekdays:
        if 700 <= attendees <= 1000:
            return "Successful"
        else:
            return "Unsuccessful"

    if day in weekends:
        if attendees >= 1500:
            return "Successful"
        else:
            return "Unsuccessful"

print(classifySuccessOfParty(day, attendees))