from datetime import datetime

LIMIT = 5      
WINDOW = 60 

total = 0          
counts = {}        
recent = {}        
flagged = set()    


def get_ip(line):
    words = line.split()
    position = words.index("from")
    return words[position+1]


def get_time(line):
    return datetime.strptime("2026 " + line[:15], "%Y %b %d %H:%M:%S")


with open("sample.log") as file:
    for line in file:

        if "Failed password" in line:
            ip = get_ip(line)
            time = get_time(line)

            total+=1

            counts[ip]= counts.get(ip,0)+1
        

            if ip not in recent:
                recent[ip] = []
            recent[ip].append(time)
            while (time - recent[ip][0]).total_seconds() > WINDOW:
                recent[ip].pop(0)               
            if len(recent[ip]) >= LIMIT:
                flagged.add(ip)

        elif "Accepted password" in line:
            ip = get_ip(line)

            if ip in flagged:
                print("WARNING:",ip,"FAILED LOG 5 TIMES IN A MINUTE BEFORE A SUCCESSFUL LOG - POSSIBLE BREAK IN")
            

print("Total failed:", total)
print("Per address:", counts)
print("Flagged:", flagged)
