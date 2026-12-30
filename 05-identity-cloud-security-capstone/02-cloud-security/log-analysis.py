
import json
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "cloudtrail-events.json"
OUTPUT_FILE = BASE_DIR / "cloudtrail-findings.csv"

with INPUT_FILE.open("r", encoding="utf-8") as file:
    events = json.load(file)

findings = []

for event in events:

    event_name = event.get("eventName", "")
    event_source = event.get("eventSource", "")
    event_time = event.get("eventTime", "")
    source_ip = event.get("sourceIPAddress", "")

    identity = event.get("userIdentity", {})
    username = identity.get("userName", "Unknown")

    finding = None
    details = ""

    if event_name == "ConsoleLogin":
        response = event.get("responseElements", {})
        login_result = response.get("ConsoleLogin", "")

        if login_result == "Failure":
            finding = "Failed console login"
            details = "Review repeated authentication failures."

    elif event_name == "PutUserPolicy":
        parameters = event.get("requestParameters", {})
        target_user = parameters.get("userName", "Unknown")
        policy_name = parameters.get("policyName", "Unknown")

        finding = "IAM policy modification"
        details = (
            f"Policy {policy_name} was added to "
            f"target user {target_user}. Verify approval."
        )

    elif event_name == "GetObject":
        parameters = event.get("requestParameters", {})
        bucket = parameters.get("bucketName", "Unknown")
        object_key = parameters.get("key", "Unknown")

        finding = "S3 object retrieval"
        details = (
            f"Review whether {username} was authorized "
            f"to access {bucket}/{object_key}."
        )

    if finding:
        findings.append({
            "EventTime": event_time,
            "EventSource": event_source,
            "EventName": event_name,
            "Username": username,
            "SourceIP": source_ip,
            "Finding": finding,
            "Details": details
        })

if findings:
    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        fieldnames = findings[0].keys()

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(findings)

    print("Log analysis completed.")
    print(f"Events analyzed: {len(events)}")
    print(f"Findings generated: {len(findings)}")
    print(f"Output saved to: {OUTPUT_FILE}")

    for item in findings:
        print(
            item["EventTime"],
            "|",
            item["Username"],
            "|",
            item["Finding"]
        )

else:
    print("No matching findings detected.")
