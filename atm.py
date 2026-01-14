import json
import os
import datetime
DB_FILE = "atm_data.json"
def load_data():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, ValueError):
            return {}
    else:
        default_data = {
            "admin": {"pin": "0000", "balance": 10000.0, "history": []}
        }
        save_data(default_data)
        return default_data
def save_data(data):
    with open(DB_FILE, "w") as file:
        json.dump(data, file, indent=4)
def get_timestamp():
    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")
def create_user(all_users):
    print("\n--- 🆕 Create New Account ---")
    username = input("Enter new username: ").strip()
    if username in all_users:
        print("❌ Username already exists! Try logging in.")
        return
    pin = input(f"Create a 4-digit PIN for '{username}': ").strip()
    if len(pin) != 4 or not pin.isdigit():
        print("❌ Invalid PIN. It must be 4 digits.")
        return
    all_users[username] = {
        "pin": pin,
        "balance": 0.0,
        "history": []
    }
    save_data(all_users)
    print(f"✅ Account created successfully for '{username}'!")
def view_users(all_users):
    print("\n--- 👥 Registered Users ---")
    if not all_users:
        print("No users found.")
    else:
        print(f"{'Username':<15} | {'Balance':<10}")
        print("-" * 30)
        for user, data in all_users.items():
            print(f"{user:<15} | ₹{data['balance']:.2f}")
def atm_session(username, all_users):
    current_user = all_users[username]
    while True:
        print(f"\n====== 🏧 ATM Menu ({username}) ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Transaction History")
        print("5. Logout")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            print(f"💰 Your balance is: ₹{current_user['balance']:.2f}")
        elif choice == '2':
            try:
                amount = float(input("Enter amount to deposit: ₹"))
                if amount <= 0:
                    print("⚠️ Positive amount required.")
                    continue
                current_user['balance'] += amount
                entry = f"[{get_timestamp()}] Deposited ₹{amount:.2f}"
                current_user['history'].append(entry)
                save_data(all_users)
                print(f"✅ ₹{amount:.2f} deposited.")
            except ValueError:
                print("❌ Invalid input.")
        elif choice == '3':
            try:
                amount = float(input("Enter amount to withdraw: ₹"))
                if amount <= 0:
                    print("⚠️ Positive amount required.")
                    continue
                if amount <= current_user['balance']:
                    current_user['balance'] -= amount
                    entry = f"[{get_timestamp()}] Withdrawn ₹{amount:.2f}"
                    current_user['history'].append(entry)
                    save_data(all_users)
                    print(f"✅ ₹{amount:.2f} withdrawn.")
                else:
                    print("❌ Insufficient funds.")
            except ValueError:
                print("❌ Invalid input.")
        elif choice == '4':
            print(f"\n📜 History for {username}:")
            if current_user['history']:
                for entry in current_user['history']:
                    print(entry)
            else:
                print("No transactions yet.")

        elif choice == '5':
            print(f"👋 Logging out {username}...")
            break
        else:
            print("❌ Invalid option.")
def main_system():
    while True:
        all_users = load_data()
        print("\n🏠 === WELCOME TO PYTHON ATM SYSTEM ===")
        print("1. Access ATM (Login)")
        print("2. Create New User")
        print("3. View All Users")
        print("4. Exit System")
        main_choice = input("Select an option (1-4): ").strip()
        if main_choice == '1':
            user_input = input("\nEnter Username: ").strip()
            if user_input in all_users:
                pin_input = input("Enter PIN: ").strip()
                if all_users[user_input]["pin"] == pin_input:
                    print(f"✅ Login Successful!")
                    atm_session(user_input, all_users)
                else:
                    print("❌ Incorrect PIN.")
            else:
                print("❌ User not found.")
        elif main_choice == '2':
            create_user(all_users)
        elif main_choice == '3':
            view_users(all_users)
        elif main_choice == '4':
            print("👋 System Shutdown. Goodbye!")
            break
        else:
            print("❌ Invalid selection.")
if __name__ == "__main__":
    main_system()