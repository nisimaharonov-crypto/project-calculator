"""new_name=[]
names_list = [
    "Emma", "Liam", "Olivia", "Noah", "Emma", "Oliver", "Ava", "Elijah", "Sophia", "Lucas",
    "Emma", "Liam", "Isabella", "Mason", "Mia", "Liam", "Emma", "Ethan", "Charlotte", "Aiden",
    "Olivia", "Noah", "Amelia", "Oliver", "Emma", "Sophia", "Liam", "Harper", "Emma", "Evelyn",
    "Noah", "Liam", "Abigail", "Oliver", "Emma", "Sophia", "Noah", "Emily", "Liam", "Aria",
    "Olivia", "Emma", "Ella", "Noah", "Liam", "Scarlett", "Oliver", "Emma", "Sophia", "Grace",
    "Liam", "Chloe", "Noah", "Emma", "Olivia", "Liam", "Victoria", "Oliver", "Sophia", "Noah",
    "Emma", "Liam", "Riley", "Olivia", "Noah", "Zoey", "Emma", "Sophia", "Liam", "Lily",
    "Oliver", "Hannah", "Noah", "Emma", "Liam", "Olivia", "Nora", "Sophia", "Emma", "Liam",
    "Noah", "Oliver", "Olivia", "Emma", "Liam", "Sophia", "Stella", "Noah", "Emma", "Penelope",
    "Liam", "Olivia", "Noah", "Emma", "Oliver", "Sophia", "Liam", "Layla", "Emma", "Noah",
    "James", "Benjamin", "Olivia", "William", "Emma", "Henry", "Sophia", "Alexander", "Liam", "Michael",
    "Daniel", "Noah", "Emma", "Jacob", "Olivia", "Logan", "Sophia", "Jackson", "Liam", "Sebastian",
    "Emma", "Noah", "Jack", "Olivia", "Aiden", "Sophia", "Emma", "Owen", "Liam", "Samuel",
    "Noah", "Ryan", "Emma", "Olivia", "Nathan", "Sophia", "Liam", "Leo", "Emma", "Noah",
    "Olivia", "David", "Sophia", "Emma", "Liam", "Joseph", "Noah", "Olivia", "Emma", "Sophia",
    "Liam", "Carter", "Noah", "Emma", "Olivia", "John", "Sophia", "Liam", "Emma", "Noah",
    "Wyatt", "Olivia", "Emma", "Sophia", "Liam", "Noah", "Luke", "Emma", "Olivia", "Sophia",
    "Gabriel", "Liam", "Emma", "Noah", "Olivia", "Anthony", "Sophia", "Emma", "Liam", "Noah",
    "Dylan", "Olivia", "Emma", "Sophia", "Lincoln", "Liam", "Noah", "Emma", "Olivia", "Sophia",
    "Liam", "Emma", "Noah", "Jaxon", "Olivia", "Sophia", "Emma", "Liam", "Noah", "Asher"]
for i in names_list:
    if  names_list.count(i)>5:
        if i not in new_name:
            new_name.append(i)
            print(f"new name: {i}")"""






new_name=[]
names_list = [
    "Emma", "Liam", "Olivia", "Noah", "Emma", "Oliver", "Ava", "Elijah", "Sophia", "Lucas",
    "Emma", "Liam", "Isabella", "Mason", "Mia", "Liam", "Emma", "Ethan", "Charlotte", "Aiden",
    "Olivia", "Noah", "Amelia", "Oliver", "Emma", "Sophia", "Liam", "Harper", "Emma", "Evelyn",
    "Noah", "Liam", "Abigail", "Oliver", "Emma", "Sophia", "Noah", "Emily", "Liam", "Aria",
    "Olivia", "Emma", "Ella", "Noah", "Liam", "Scarlett", "Oliver", "Emma", "Sophia", "Grace",
    "Liam", "Chloe", "Noah", "Emma", "Olivia", "Liam", "Victoria", "Oliver", "Sophia", "Noah",
    "Emma", "Liam", "Riley", "Olivia", "Noah", "Zoey", "Emma", "Sophia", "Liam", "Lily",
    "Oliver", "Hannah", "Noah", "Emma", "Liam", "Olivia", "Nora", "Sophia", "Emma", "Liam",
    "Noah", "Oliver", "Olivia", "Emma", "Liam", "Sophia", "Stella", "Noah", "Emma", "Penelope",
    "Liam", "Olivia", "Noah", "Emma", "Oliver", "Sophia", "Liam", "Layla", "Emma", "Noah",
    "James", "Benjamin", "Olivia", "William", "Emma", "Henry", "Sophia", "Alexander", "Liam", "Michael",
    "Daniel", "Noah", "Emma", "Jacob", "Olivia", "Logan", "Sophia", "Jackson", "Liam", "Sebastian",
    "Emma", "Noah", "Jack", "Olivia", "Aiden", "Sophia", "Emma", "Owen", "Liam", "Samuel",
    "Noah", "Ryan", "Emma", "Olivia", "Nathan", "Sophia", "Liam", "Leo", "Emma", "Noah",
    "Olivia", "David", "Sophia", "Emma", "Liam", "Joseph", "Noah", "Olivia", "Emma", "Sophia",
    "Liam", "Carter", "Noah", "Emma", "Olivia", "John", "Sophia", "Liam", "Emma", "Noah",
    "Wyatt", "Olivia", "Emma", "Sophia", "Liam", "Noah", "Luke", "Emma", "Olivia", "Sophia",
    "Gabriel", "Liam", "Emma", "Noah", "Olivia", "Anthony", "Sophia", "Emma", "Liam", "Noah",
    "Dylan", "Olivia", "Emma", "Sophia", "Lincoln", "Liam", "Noah", "Emma", "Olivia", "Sophia",
    "Liam", "Emma", "Noah", "Jaxon", "Olivia", "Sophia", "Emma", "Liam", "Noah", "Asher"]
for i in names_list:
    if  names_list.count(i)>5:
        if i not in new_name:
            new_name.append(i)
            print(f"new name: {i}")
            new_name.sort()
            new_name.reverse()
            print(f"new name: {i}")

