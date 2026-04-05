import requests
from datetime import datetime

# ==========================================
# Task 4 Setup: Error Logger Function
# (Defining this first so we can use it everywhere else)
# ==========================================
def log_error(location, error_msg):
    # get current time
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # format it how the assignment asked
    log_entry = f"[{now}] ERROR in {location}: {error_msg}\n"
    
    # append mode 'a' so we don't overwrite previous logs
    with open("error_log.txt", "a", encoding="utf-8") as file:
        file.write(log_entry)


# ==========================================
# Task 1: File Read & Write Basics
# ==========================================
print("--- TASK 1: FILE I/O ---\n")

# Part A - Write and Append
initial_notes = [
    "Topic 1: Variables store data. Python is dynamically typed.\n",
    "Topic 2: Lists are ordered and mutable.\n",
    "Topic 3: Dictionaries store key-value pairs.\n",
    "Topic 4: Loops automate repetitive tasks.\n",
    "Topic 5: Exception handling prevents crashes.\n"
]

# Write mode
with open("python_notes.txt", "w", encoding="utf-8") as file:
    file.writelines(initial_notes)
print("File written successfully.")

# Append mode
with open("python_notes.txt", "a", encoding="utf-8") as file:
    file.write("Topic 6: APIs let programs talk to the internet.\n")
    file.write("Topic 7: Writing clean code saves you headaches later.\n")
print("Lines appended.\n")


# Part B - Read and Search
with open("python_notes.txt", "r", encoding="utf-8") as file:
    all_lines = file.readlines()

line_count = 0
print("File Contents:")
for i in range(len(all_lines)):
    # strip() removes the hidden \n newline character at the end
    clean_line = all_lines[i].strip()
    print(f"{i + 1}. {clean_line}")
    line_count += 1

print(f"\nTotal lines in file: {line_count}")

# Ask user for a search word
search_word = input("\nEnter a keyword to search in the notes: ")
found_match = False

for line in all_lines:
    if search_word.lower() in line.lower():
        print(f"Found match: {line.strip()}")
        found_match = True

if not found_match:
    print("No matches found for that word.")
print("\n")


# ==========================================
# Task 3: Exception Handling (Parts A & B)
# ==========================================
print("--- TASK 3A & 3B: GUARDED FUNCTIONS ---\n")

# Guarded Calculator
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))
print("'ten' / 2 =", safe_divide("ten", 2))
print()

# Guarded File Reader
def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None
    finally:
        print("File operation attempt complete.")

print("Trying to read python_notes.txt:")
read_file_safe("python_notes.txt")

print("\nTrying to read a fake file:")
read_file_safe("ghost_file.txt")
print("\n")


# ==========================================
# Task 2 & Task 3C: API Integration
# ==========================================
print("--- TASK 2 & 3C: ROBUST API CALLS ---\n")

# Step 1: Fetch and display
try:
    # adding timeout=5 as requested in Task 3C
    response = requests.get("https://dummyjson.com/products?limit=20", timeout=5)
    data = response.json()
    products_list = data["products"]

    print(f"{'ID':<3} | {'Title':<30} | {'Category':<13} | {'Price':<8} | Rating")
    print("----|--------------------------------|---------------|----------|-------")
    
    for p in products_list:
        print(f"{p['id']:<3} | {p['title']:<30} | {p['category']:<13} | ${p['price']:<7} | {p['rating']}")

    # Step 2: Filter and Sort
    # Using list comprehension to get good ratings
    top_products = [p for p in products_list if p['rating'] >= 4.5]
    
    # Sort by price descending
    # lambda is just a mini function to tell sort() to look at the 'price' key
    top_products.sort(key=lambda item: item['price'], reverse=True)

    print("\n--- Highly Rated Products (>= 4.5) Sorted by Price ---")
    for p in top_products:
        print(f"{p['title']} - ${p['price']} (Rating: {p['rating']})")

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
    log_error("fetch_products", "ConnectionError — No connection could be made")
except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
    log_error("fetch_products", "Timeout — Server took too long to respond")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
    log_error("fetch_products", f"Exception — {e}")


# Step 3: Search by Category (Laptops)
try:
    lap_response = requests.get("https://dummyjson.com/products/category/laptops", timeout=5)
    lap_data = lap_response.json()
    
    print("\n--- Laptops ---")
    for laptop in lap_data["products"]:
        print(f"{laptop['title']} - ${laptop['price']}")
except Exception as e:
    print(f"Error fetching laptops: {e}")


# Step 4: Simulated POST Request
try:
    my_new_product = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }
    post_res = requests.post("https://dummyjson.com/products/add", json=my_new_product, timeout=5)
    print("\n--- POST Request Response ---")
    print(post_res.json())
except Exception as e:
    print(f"Error posting data: {e}")
print("\n")


# ==========================================
# Task 3D: Input Validation Loop
# ==========================================
print("--- TASK 3D: INTERACTIVE LOOKUP ---\n")

while True:
    user_input = input("Enter a product ID to look up (1–100), or 'quit' to exit: ")
    
    if user_input.lower() == 'quit':
        print("Exiting search.")
        break
        
    # Validation: check if it's a whole number
    if not user_input.isdigit():
        print("Warning: Please enter a valid number.\n")
        continue
        
    prod_id = int(user_input)
    
    # Validation: check range
    if prod_id < 1 or prod_id > 100:
        print("Warning: ID must be between 1 and 100.\n")
        continue
        
    # Make the API call safely
    try:
        url = f"https://dummyjson.com/products/{prod_id}"
        lookup_response = requests.get(url, timeout=5)
        
        # Check for 404 (Not Found)
        if lookup_response.status_code == 404:
            print("Product not found.\n")
        elif lookup_response.status_code == 200:
            item_data = lookup_response.json()
            print(f"Result: {item_data['title']} - ${item_data['price']}\n")
        else:
            print(f"Got unexpected status code: {lookup_response.status_code}\n")
            
    except requests.exceptions.ConnectionError:
        print("Connection failed.\n")
    except requests.exceptions.Timeout:
        print("Request timed out.\n")
    except Exception as e:
        print(f"Error looking up product: {e}\n")


# ==========================================
# Task 4 Execution: Forcing Logs
# ==========================================
print("\n--- TASK 4: ERROR LOGGER TEST ---\n")

# 1. Force a ConnectionError by hitting a fake URL
try:
    print("Attempting to connect to a fake website...")
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=3)
except requests.exceptions.ConnectionError:
    print("Caught connection error! Logging it...")
    log_error("force_error_test", "ConnectionError — No connection could be made to fake URL")
except Exception:
    pass # ignoring other errors just for this test

# 2. Force an HTTP 404 Error by looking up ID 999
try:
    print("Attempting to look up non-existent product ID 999...")
    bad_res = requests.get("https://dummyjson.com/products/999", timeout=3)
    if bad_res.status_code != 200:
        print(f"Caught HTTP {bad_res.status_code} error! Logging it...")
        log_error("lookup_product", f"HTTPError — {bad_res.status_code} Not Found for product ID 999")
except Exception:
    pass

# Read and print the final log contents
print("\n--- Final Contents of error_log.txt ---")
try:
    with open("error_log.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Log file is missing!")