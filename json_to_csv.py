import json
import csv
 
def make_url(base, handle):
    """Convert handle or partial link into a full URL."""
    if not handle:
        return ""
    handle = handle.strip()
    if handle.startswith("http"):
        return handle
    return f"{base}{handle}"
 
# Load JSON data from file
with open("input.json", "r", encoding="utf-8") as f:
    data = json.load(f)
 
# Open CSV file for writing
with open("output.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
 
    # Write header
    writer.writerow(["Name", "Twitter", "LinkedIn", "Instagram"])
 
    # Loop through entries
    for entry in data.get("entries", []):
        user = entry.get("user", {})
 
        name = user.get("name", "")
        twitter = make_url("https://twitter.com/", user.get("twitter_handle"))
        linkedin = make_url("https://www.linkedin.com", user.get("linkedin_handle"))
        instagram = make_url("https://www.instagram.com/", user.get("instagram_handle"))
 
        # Write row (include even if some fields are empty)
        writer.writerow([name, twitter, linkedin, instagram])
 
print("CSV file created: output.csv")