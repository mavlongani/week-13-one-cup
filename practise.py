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

