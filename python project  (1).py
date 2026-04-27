import json

def load():
    try:
        with open("events.json", "r") as f:
            return json.load(f)
    except:
        return []

def save(events):
    with open("events.json", "w") as f:
        json.dump(events, f)

def conflict(events, new):
    for e in events:
        if e["room"] == new["room"] and e["date"] == new["date"]:
            return True
    return False

events = load()

while True:
    print("\n1.Add 2.View 3.Search 4.Delete 5.Update 6.Count 7.Exit")
    ch = input("Choice: ")

    if ch == "1":
        title = input("Title: ")
        room = input("Room: ")
        date = input("Date: ")

        new = {"title": title, "room": room, "date": date}

        if conflict(events, new):
            print("Conflict!")
        else:
            events.append(new)
            save(events)
            print("Added")

    elif ch == "2":
        for e in events:
            print(e)

    elif ch == "3":
        s = input("Search title: ")
        for e in events:
            if s.lower() in e["title"].lower():
                print(e)

    elif ch == "4":
        t = input("Delete title: ")
        events = [e for e in events if e["title"] != t]
        save(events)
        print("Deleted")

    elif ch == "5":
        t = input("Update title: ")
        for e in events:
            if e["title"] == t:
                e["room"] = input("New Room: ")
                e["date"] = input("New Date: ")
        save(events)
        print("Updated")

    elif ch == "6":
        print("Total Events:", len(events))

    else:
        break