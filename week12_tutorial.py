log_data = """[INFO] System started successfully
[WARNING] Memory usage high
[ERROR] Database connection failed
[INFO] User logged in
[ERROR] Payment gateway timeout
[INFO] Scheduled backup complete
[ERROR] Disk space critical"""

with open("server_log.txt", "r") as file_in, \
    open('urgent_alerts_txt', 'w') as file_out:
    counter = 0
    for line in file_in:
        if "ERROR" in line:
            file_out.write(line)
            counter += 1
        print(counter)
            


    
    

#Reads server_log.txt.
#Checks each line to see if it contains the substring "ERROR" (case-sensitive).
#If it does, write that line to a new file called urgent_alerts.txt.
#At the end, print how many errors were found.