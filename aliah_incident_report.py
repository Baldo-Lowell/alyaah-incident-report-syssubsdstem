reports = []
id = 1

while True:
    print("\n1.Submit\n2.Review\n3.Update\n4.Count\n5.Exit")
    ch = input("Choice: ")

    
    if ch == "1":
        name = input("Name: ")
        inc = input("Incident: ").lower()
        pri = input("Priority: ").lower()
        des = input("Description: ")
        ev = input("Evidence (yes/no): ").lower() == "yes"

        # RULES
        if inc not in ["lost id", "room issue", "lab equipment damage", "bullying"]:
            st = "Rejected"
        elif len(des.split()) < 5:
            st = "Needs Revision"
        elif pri == "high" and ev:
            st = "For Review"
        else:
            st = "On Progress"

        reports.append({
            "id": id,
            "name": name,
            "incident": inc,
            "priority": pri,
            "description": des,
            "evidence": ev,
            "status": st
        })

        print("Report ID:", id)
        print("Status:", st)
        id += 1

    else:
        print("Invalid choice.")