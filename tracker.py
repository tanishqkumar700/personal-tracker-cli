import os, platform, datetime, json

FILENAME = "tracker_data.json"


def clear_screen():
    cmd = 'cls' if platform.system() == 'Windows' else 'clear'
    os.system(cmd)

def pause():
    input("\nPress Enter to continue...")

def load_data():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, 'r') as f:
        try:
            return json.load(f)
        except:
            return []  

def save_data(items):
    with open(FILENAME, 'w') as f:
        json.dump(items, f, indent=2)

def _get_index(msg, items):
    list_items(items)
    if not items: 
        return None
    try:
        ch = input(msg)
        idx = int(ch) - 1
        if 0 <= idx < len(items):
            return idx
        print("Number not in range.")
    except:
        print("That wasn’t a valid number.")
    return None


def list_items(items, filter_status=None):
    print("\n-- Current items --")
    if len(items) == 0:
        print(">> The list is empty.")
    else:
        for i, it in enumerate(items, 1):
            if filter_status and it['status'] != filter_status:
                continue
            ts = it['timestamp']
            print(f"{i}) {it['text']} [{it['status']}] ({it['category']}, {ts})")
    print("-------------------")

def add_item(items):
    new = input("Enter Description: ").strip()
    if not new:
        print("Cannot add a blank item.")
        return
    category = input("Category (default=general): ").strip() or "general"
    item = {
        "text": new,
        "status": "pending",
        "category": category,
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    items.append(item)
    save_data(items)
    print("Added:", new)

def update_item(items):
    i = _get_index("Which one to update? ", items)
    if i is not None:
        old = items[i]
        print(f"Old: {old['text']} [{old['status']}]")
        new_val = input("New text (leave blank = keep): ").strip()
        if new_val:
            old['text'] = new_val
        new_status = input("Mark as (pending/done/skip): ").strip().lower()
        if new_status in ("pending", "done"):
            old['status'] = new_status
        old['timestamp'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        items[i] = old
        save_data(items)
        print("Item updated!")

def delete_item(items):
    i = _get_index("Which one to delete? ", items)
    if i is not None:
        gone = items.pop(i)
        save_data(items)
        print("Removed:", gone['text'])

def search_items(items):
    term = input("Search for: ").strip().lower()
    results = [it for it in items if term in it['text'].lower()]
    print("\n-- Search results --")
    if results:
        for i, it in enumerate(results, 1):
            print(f"{i}) {it['text']} [{it['status']}] ({it['category']})")
    else:
        print(">> Nothing found.")
    print("-------------------")


def show_menu():
    print("\n== Personal Tracker ==")
    print("1) See everything")
    print("2) What's left to do")
    print("3) Add something new")
    print("4) Edit/mark something")
    print("5) Toss it out")
    print("6) Find stuff")
    print("7) Exit the tracker")
    print("------------")

def main():
    items = load_data()
    while True:
        clear_screen()
        show_menu()
        choice = input("Pick: ").strip()

        if choice == "1":
            list_items(items); pause()
        elif choice == "2":
            list_items(items, filter_status="pending"); pause()
        elif choice == "3":
            add_item(items); pause()
        elif choice == "4":
            update_item(items); pause()
        elif choice == "5":
            delete_item(items); pause()
        elif choice == "6":
            search_items(items); pause()
        elif choice == "7":
            save_data(items)
            print("Goodbye, your progress is saved!")
            break
        else:
            print("Not a valid option, please try again.")
            pause()

if __name__ == "__main__":
    main()
