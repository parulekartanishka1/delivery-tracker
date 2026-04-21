import sqlite3 # sql library with database funtions
from datetime import datetime # date n time from datetime library

# created a database usong sqlite3
def init_db():
    conn = sqlite3.connect("delivery.db") # conn is var name, sqlite3 is library of pythin which handles sql, .connect is basically creating/ opening the file named delivery_db.
    cursor = conn.cursor() # the pen or text line or something which helps u to write.
    cursor.execute('''    
                   CREATE TABLE IF  NOT EXISTS packages(
                   id TEXT PRIMARY KEY,
                   sender TEXT,
                   receiver TEXT,
                   destination TEXT,
                   status TEXT,
                   last_updated TEXT )
                   ''' )    #execute() is used to ru the sql command in the db file.
    
    conn.commit() # saving the changes
    conn.close()  # and closing the db file


class Package:
    def __init__(self, id, sender , receiver, destination):  # self is used for object ref and __init__ is self calling or automatically activating.
        self.id = id  # whatever the objec has vslues for these terms it will be added to the 
        self.sender = sender
        self.receiver = receiver
        self.destination = destination
        self.status = "Pending" #Default 
        self.last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    
    def save(self):
        conn = sqlite3.connect("delivery.db")
        cursor = conn.cursor()
        cursor.execute('''
                       INSERT INTO packages
                       (id, sender, receiver, destination , status, last_updated)
                       VALUES (?, ?, ?, ?, ?, ?)
                       ''', (self.id ,self.sender, self.receiver, self.destination , self.status, self.last_updated))
        conn.commit()
        conn.close()
        print(f"Package {self.id} added successfully!")

class DeliveryTracker:
    
    def add_package(self):
        print("\n--- Add New Package ---")
        id = input("Enter Package ID (e.g. PKG001): ")
        sender = input("Enter Sender Name: ")
        receiver = input("Enter Receiver Name: ")
        destination = input("Enter Destination: ")
        
        package = Package(id, sender, receiver, destination)
        package.save()

    def view_all(self):
        print("\n--- All Packages ---")
        conn = sqlite3.connect("delivery.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM packages")
        packages = cursor.fetchall()
        conn.close()

        if len(packages) == 0:
            print("No packages found!")
        else:
            for p in packages:
                print(f"\nID: {p[0]} | Sender: {p[1]} | Receiver: {p[2]} | Destination: {p[3]} | Status: {p[4]} | Updated: {p[5]}")

    def track_package(self):
        print("\n--- Track Package ---")
        id = input("Enter Package ID: ")
        conn = sqlite3.connect("delivery.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM packages WHERE id=?", (id,))
        p = cursor.fetchone()
        conn.close()

        if p is None:
            print("Package not found!")
        else:
            print(f"\nID: {p[0]} | Sender: {p[1]} | Receiver: {p[2]} | Destination: {p[3]} | Status: {p[4]} | Updated: {p[5]}")

    def update_status(self):
        print("\n--- Update Package Status ---")
        id = input("Enter Package ID: ")
        print("1. Pending")
        print("2. In Transit")
        print("3. Delivered")
        choice = input("Enter new status (1/2/3): ")

        if choice == "1":
            status = "Pending"
        elif choice == "2":
            status = "In Transit"
        elif choice == "3":
            status = "Delivered"
        else:
            print("Invalid choice!")
            return

        conn = sqlite3.connect("delivery.db")
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE packages 
            SET status=?, last_updated=?
            WHERE id=?
        ''', (status, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), id))
        conn.commit()
        conn.close()
        print(f"Status updated to {status}!")

init_db() #called the function initdb(basically creation of db.)
print("Database ready!!")

def main():
    init_db()
    tracker = DeliveryTracker()
    
    while True:
        print("\n===== DELIVERY TRACKER =====")
        print("1. Add New Package")
        print("2. View All Packages")
        print("3. Track a Package")
        print("4. Update Package Status")
        print("5. Exit")
        
        choice = input("\nEnter choice (1-5): ")
        
        if choice == "1":
            tracker.add_package()
        elif choice == "2":
            tracker.view_all()
        elif choice == "3":
            tracker.track_package()
        elif choice == "4":
            tracker.update_status()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

main()

    