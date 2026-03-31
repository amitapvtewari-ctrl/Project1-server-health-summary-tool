import json


def get_status(metric_name, value):
    """
    Returns status based on metric thresholds.
    """
    if metric_name == "cpu":
        if value > 85:
            return "WARNING"
        else:
            return "OK"

    elif metric_name == "ram":
        if value > 85:
            return "WARNING"
        else:
            return "OK"

    elif metric_name == "disk":
        if value > 90:
            return "CRITICAL"
        elif value > 75:
            return "WARNING"
        else:
            return "OK"

    return "UNKNOWN"


def get_backup_status(backup_value):
    """
    Returns backup health status.
    """
    if backup_value.strip().lower() == "success":
        return "OK"
    else:
        return "CRITICAL"


def get_overall_health(cpu_status, ram_status, disk_status, backup_status):
    """
    Returns overall server health based on all statuses.
    """
    statuses = [cpu_status, ram_status, disk_status, backup_status]

    if "CRITICAL" in statuses:
        return "CRITICAL"
    elif "WARNING" in statuses:
        return "WARNING"
    else:
        return "HEALTHY"


def get_reason(cpu_status, ram_status, disk_status, backup_status):
    """
    Builds reason summary for warning/critical conditions.
    """
    reasons = []

    if cpu_status == "WARNING":
        reasons.append("CPU usage is high")

    if ram_status == "WARNING":
        reasons.append("RAM usage is high")

    if disk_status == "WARNING":
        reasons.append("Disk usage is high")

    if disk_status == "CRITICAL":
        reasons.append("Disk usage is critically high")

    if backup_status == "CRITICAL":
        reasons.append("Backup status is failed")

    if not reasons:
        return "All checks are within normal limits"

    return ", ".join(reasons)


def load_server_data(filename):
    """
    Loads server data from JSON file.
    """
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"ERROR: File '{filename}' not found.")
        return None
    except json.JSONDecodeError:
        print(f"ERROR: File '{filename}' contains invalid JSON.")
        return None


def generate_report(data):
    """
    Generates health report text.
    """
    server_name = data.get("server_name", "Unknown")
    cpu = data.get("cpu", 0)
    ram = data.get("ram", 0)
    disk = data.get("disk", 0)
    uptime_days = data.get("uptime_days", 0)
    backup_status_raw = data.get("backup_status", "Unknown")

    cpu_status = get_status("cpu", cpu)
    ram_status = get_status("ram", ram)
    disk_status = get_status("disk", disk)
    backup_status = get_backup_status(backup_status_raw)

    overall_health = get_overall_health(cpu_status, ram_status, disk_status, backup_status)
    reason = get_reason(cpu_status, ram_status, disk_status, backup_status)

    report = f"""
Server Health Summary
---------------------
Server Name   : {server_name}
CPU Usage     : {cpu}% ({cpu_status})
RAM Usage     : {ram}% ({ram_status})
Disk Usage    : {disk}% ({disk_status})
Uptime        : {uptime_days} days
Backup Status : {backup_status_raw} ({backup_status})

Overall Health: {overall_health}
Reason        : {reason}
"""
    return report.strip()


def save_report(filename, report_text):
    """
    Saves report to output file.
    """
    try:
        with open(filename, "w") as file:
            file.write(report_text)
        print(f"Report saved successfully to '{filename}'")
    except Exception as e:
        print(f"ERROR: Could not save report. {e}")


def main():
    input_file = "sample_input.json"
    output_file = "sample_output.txt"

    data = load_server_data(input_file)

    if data:
        report = generate_report(data)
        print("\n" + report + "\n")
        save_report(output_file, report)


if __name__ == "__main__":
    main()