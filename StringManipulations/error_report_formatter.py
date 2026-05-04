def format_error_report(raw_logs):
    formatted_lines = []

    for line in raw_logs.splitlines():
        cleaned_line = line.strip()
        if not cleaned_line:
            continue

        if ":" in cleaned_line:
            header, message = cleaned_line.split(":", 1)
        else:
            header, message = cleaned_line, ""

        words = header.replace("line", "line ").split()
        log_type = words[0].capitalize()
        line_number = words[-1] if len(words) > 1 else "Unknown"
        formatted_lines.append(f"{log_type}: line {line_number} - {message.strip()}")

    return "\n".join(formatted_lines)


raw_logs = "ERROR at line12: missing ; \nWARNING at line15: unused variable"
print(format_error_report(raw_logs))
