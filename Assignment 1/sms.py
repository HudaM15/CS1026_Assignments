# Name: Huda Mohiuddin
# Date: Tuesday, January 13, 2026
# This program asks for a message, SMS cost, and a word to censor.
# It cleans the message, determines how many SMS segments are needed,
# calculates the total cost, and displays a summary.

# User inputs
sms_message = input("Enter the SMS message text: ")
cost_per_sms = float(input("Enter the SMS cost per segment: $"))
censor_word = input("Enter the word to censor: ")

# Clean and censor message
sms_message = sms_message.strip()
sms_message = sms_message.lower()
censor_word = censor_word.lower()
sms_message = sms_message.replace(censor_word, "***")

# Calculate message stats
num_characters = len(sms_message)
# Round up to the next 160-character SMS segment
num_segments = (num_characters + 159) // 160
total_cost = round(num_segments * cost_per_sms, 2)

# Output
divider = "=" * 30
print(divider)
print(sms_message)
print(divider)
print("Characters:", num_characters)
print("Segments:", num_segments)
print(f"Cost: ${total_cost}")
