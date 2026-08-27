# Name: Huda Mohiuddin
# Date: Tuesday, January 13, 2026
# This program asks for a file size and download speed, then calculates and
# displays how long the download will take in hours, minutes, and seconds.

# User inputs
file_size_MB = float(input("Enter the file size (in MB): "))
download_speed_Mbps = float(input("Enter the download speed (in Mbps): "))

# Convert to megabits and calculate total download time
file_size_mb = file_size_MB * 8
total_seconds = round(file_size_mb / download_speed_Mbps)

# Break total seconds into hours, minutes, seconds
num_hours = total_seconds // 3600
num_minutes = (total_seconds % 3600) // 60
num_seconds = (total_seconds % 3600) % 60

# Output
print(f"\nEstimated download time: "
      f"{int(num_hours)}:{int(num_minutes)}:{int(num_seconds)}")
