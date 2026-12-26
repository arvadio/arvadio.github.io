import csv
import io
import arvadio

def summarize(question, files):
    rows = []
    for upload in files:
        if not upload.name.lower().endswith(".csv"):
            return "Choose a CSV file."
        records = csv.DictReader(io.StringIO(upload.data.decode("utf-8-sig")))
        rows.append(f"{upload.name} contains {sum(1 for _ in records)} records.")
    return " ".join(rows)

def answer(value):
    return value

arvadio.serve(answer, file_mapper=summarize)
