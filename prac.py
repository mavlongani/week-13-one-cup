def filter_alerts(alerts, min_severity):
    result = []
    for alert in alerts:
        if alert == "":
            continue
        list_of_elements = alert.split()
        severity = list_of_elements[0][1:-1]

        if min_severity == "WATCH":
            if severity == "ADVISORY":
                continue
        elif min_severity == "WARNING":
            if severity != "WARNING":
                continue

        parts = alert.split(" - ")
        if len(parts) < 3:
            continue

        location = parts[0].split("] ")[-1]
        description = parts[-1]

        formatted = f"{severity} ({location}): {description}"
        result.append(formatted)

    return result


# ---------------------------
# Testing Inputs
# ---------------------------

weather_data = [
    "[ADVISORY] Austin - 11/05 08:00 - Dense fog reported.",
    "[ADVISORY] Dallas - 11/05 08:15 - Light rain expected.",
    "[WATCH] Houston - 11/05 12:00 - Conditions favorable for tornadoes.",
    "",
    "[WARNING] Galveston - 11/05 14:30 - Hurricane making landfall.",
    "[WARNING] Miami - 11/05 15:00 - Flash flooding imminent.",
    "[ADVISORY] Seattle - 11/05 16:00 - Light drizzle."
]

# Test Case 1: min_severity = "WATCH"
watches_and_warnings = filter_alerts(weather_data, "WATCH")
print(watches_and_warnings)

# Test Case 2: min_severity = "WARNING"
warnings_only = filter_alerts(weather_data, "WARNING")
print(warnings_only)
