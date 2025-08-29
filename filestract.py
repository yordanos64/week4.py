# Step 1: Read
with open(r"C:\Users\windows 10\Documents\python data handling\congestion_log.txt", "r") as infile:
    data = infile.read()

# Step 2: Modify
# Example: Replace "Cell" with "Network Cell"
modified_data = data.replace("Cell", "Network Cell")

# Step 3: Write to a new file
with open(r"C:\Users\windows 10\Documents\python data handling\modified_log.txt", "w") as outfile:
    outfile.write(modified_data)

print("✅ Modified file created successfully.")


# error handling example
filename = input("Enter the file name: ")

try:
    with open(filename, "r") as f:
        print(f.read())
except FileNotFoundError:
    print(f"⚠️ Sorry, the file '{filename}' does not exist. Please check the name.")

