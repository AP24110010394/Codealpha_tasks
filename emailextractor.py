import re

print("======= EMAIL EXTRACTOR =======")

# Opening the text file
file = open("data.txt", "r")

# Reading all content
content = file.read()

# Closing the file
file.close()

# Regular expression pattern for emails
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Finding emails
emails = re.findall(pattern, content)

# Creating output file
output = open("emails.txt", "w")

print("\nExtracted Email Addresses:\n")

# Writing emails into new file
for email in emails:

    print(email)

    output.write(email + "\n")

# Closing output file
output.close()

print("\nEmails saved successfully in emails.txt")