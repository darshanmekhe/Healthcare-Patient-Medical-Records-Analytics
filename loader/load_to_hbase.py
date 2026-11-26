import csv
import happybase

HBASE_HOST = "localhost"
HBASE_PORT = 9090

print("Connecting to HBase...")

connection = happybase.Connection(
    host=HBASE_HOST,
    port=HBASE_PORT
)

connection.open()

print("Connected to HBase.")

visit_table = connection.table("patient_visits")
analytics_table = connection.table("patient_analytics")
# Load Patient Visit Records

print("\nLoading patient visit records...")

with open("data/healthcare_visits.csv", "r") as file:

    reader = csv.DictReader(file)

    count = 0

    for row in reader:

        row_key = f"{row['Patient_ID']}#{row['Visit_ID']}"

        data = {
            b"patient:id": row["Patient_ID"].encode(),
            b"visit:id": row["Visit_ID"].encode(),
            b"visit:doctor": row["Doctor"].encode(),
            b"visit:department": row["Department"].encode(),
            b"visit:date": row["Visit_Date"].encode(),
            b"medical:diagnosis": row["Diagnosis"].encode(),
            b"medical:medicine": row["Medicine"].encode(),
            b"billing:amount": row["Amount"].encode()
        }

        visit_table.put(row_key.encode(), data)

        count += 1

print(f"Patient visit records loaded: {count}")


# Load Patient Analytics

print("\nLoading patient analytics...")

analytics_file = "/tmp/patient_analytics.csv"

with open(analytics_file, "r") as file:

    reader = csv.DictReader(file)

    count = 0

    for row in reader:

        row_key = row["Patient_ID"]

        data = {
            b"analytics:visit_count":
                row["Visit_Count"].encode(),

            b"analytics:total_amount":
                row["Total_Amount"].encode()
        }

        analytics_table.put(row_key.encode(), data)

        count += 1

print(f"Patient analytics records loaded: {count}")

connection.close()

print("\nHBase loading completed successfully.")
