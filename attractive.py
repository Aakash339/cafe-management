import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.filedialog import askopenfilename
from datetime import datetime
from PIL import Image, ImageTk
import os
import json
import qrcode
import random

# Get the directory of the script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Initial sample menu
initial_menu = {
    'Pizza': {
        'Chicago Style': {'price': 180, 'image': os.path.join(BASE_DIR, 'Chicago Style.png')},
        'Brick Oven Pizza': {'price': 200, 'image': os.path.join(BASE_DIR, 'Brick Oven.png')},
        'Italian Pizza': {'price': 230, 'image': os.path.join(BASE_DIR, 'Italian.png')},
        'French Bread pizza': {'price': 180, 'image': os.path.join(BASE_DIR, 'French Bread.png')},
    },
    'Pasta': {
        'Shells': {'price': 120, 'image': os.path.join(BASE_DIR, 'Shells.png')},
        'Orecchitte': {'price': 280, 'image': os.path.join(BASE_DIR, 'Orecchitte.png')},
        'Ravioli': {'price': 340, 'image': os.path.join(BASE_DIR, 'Ravioli.png')},
        'Spaghetti': {'price': 300, 'image': os.path.join(BASE_DIR, 'Spaghetti.png')},
    },
    'Burger': {
        'Cheese Burger': {'price': 150, 'image': os.path.join(BASE_DIR, 'Cheese.png')},
        'Turkey Burger': {'price': 200, 'image': os.path.join(BASE_DIR, 'Turkey.png')},
        'Falafel Burger': {'price': 230, 'image': os.path.join(BASE_DIR, 'Falafel.png')},
        'Elk Burger': {'price': 290, 'image': os.path.join(BASE_DIR, 'Elk.png')},
    },
    'Pastry': {
        'Danish Pastry': {'price': 200, 'image': os.path.join(BASE_DIR, 'Danish.png')},
        'Choux Pastry': {'price': 185, 'image': os.path.join(BASE_DIR, 'Choux.png')},
        'Flaky Pastry': {'price': 245, 'image': os.path.join(BASE_DIR, 'Flaky.png')},
        'Filo Pastry': {'price': 195, 'image': os.path.join(BASE_DIR, 'Filo.png')},
    },
    'Coffee': {
        'Latte': {'price': 130, 'image': os.path.join(BASE_DIR, 'Latte.png')},
        'Flat White': {'price': 190, 'image': os.path.join(BASE_DIR, 'Flat White.png')},
        'Americano': {'price': 110, 'image': os.path.join(BASE_DIR, 'Americano.png')},
        'Cortado': {'price': 205, 'image': os.path.join(BASE_DIR, 'Cortado.png')},
    },
    'Soft_Drink': {
        'Cola': {'price': 60, 'image': os.path.join(BASE_DIR, 'Cola.png')},
        'Lemonade': {'price': 95, 'image': os.path.join(BASE_DIR, 'Lemonade.png')},
        'Citrus Soda': {'price': 85, 'image': os.path.join(BASE_DIR, 'Citrus Soda.png')},
        'Root Beer': {'price': 160, 'image': os.path.join(BASE_DIR, 'Root Beer.png')},
    },
    'Tea': {
        'Black Tea': {'price': 35, 'image': os.path.join(BASE_DIR, 'Black.png')},
        'Green Tea': {'price': 50, 'image': os.path.join(BASE_DIR, 'Green.png')},
        'White Tea': {'price': 45, 'image': os.path.join(BASE_DIR, 'White.png')},
        'Purple Tea': {'price': 100, 'image': os.path.join(BASE_DIR, 'Purple.png')},
    },
}

# Global variables
menu = initial_menu
order_total = 0
order_items = []
current_category = None
category_frames = []
order_history = []
star_rating=0
# Load menu from JSON file
def load_menu():
    global menu
    try:
        with open('menu.json', 'r') as f:
            menu = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        menu = initial_menu

# Save menu to JSON file
def save_menu():
    with open('menu.json', 'w') as f:
        json.dump(menu, f)

# Load image
def load_image(img_path):
    try:
        img = Image.open(img_path)
        img = img.resize((80, 80), Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        messagebox.showerror("Image Error", f"Could not load image: {e}")
        return None

# Show menu UI
def show_menu():
    main_frame.pack(fill=tk.BOTH, expand=True)
    left_frame.pack(side=tk.LEFT, padx=10, pady=10)
    right_frame.pack(side=tk.RIGHT, padx=10, pady=10)

    for category in menu.keys():
        button = ttk.Button(left_frame, text=category, command=lambda c=category: toggle_category(c))
        button.pack(side=tk.TOP, padx=5, pady=5)

    feedback_label.pack(pady=5)
    feedback_entry.pack(pady=5)
    create_star_rating()
# Create star rating system
def create_star_rating():
    global star_rating
    star_frame = tk.Frame(right_frame, bg='#f5e3c1')
    star_frame.pack(pady=5)

    def set_rating(rating):
        global star_rating
        star_rating = rating
        for i in range(5):
            star_buttons[i].config(text="★" if i < rating else "☆")
         
    star_buttons = []
    for i in range(5):
        star_button = tk.Label(star_frame, text="☆", font=("Helvetica", 24), fg="gold", bg="#f5e3c1", cursor="hand2")
        star_button.bind("<Button-1>", lambda e, r=i + 1: set_rating(r))
        star_button.pack(side=tk.LEFT, padx=5)
        star_buttons.append(star_button)

    checkout_button.pack(pady=5)

    for category in menu.keys():
        category_frame = tk.Frame(main_frame, bg='lightblue')
        category_frames.append(category_frame)

# Add item to the order
def add_item(item):
    global order_total
    order_total += menu[current_category][item]['price']
    order_items.append(item)
    update_order_summary()
    messagebox.showinfo("Item Added", f"{item} has been added to your order.")

# Update the order summary
def update_order_summary():
    order_list.delete(0, tk.END)
    for item in order_items:
        order_list.insert(tk.END, item)
    order_list.insert(tk.END, f"Total: Rs{order_total}")

# Toggle category display
def toggle_category(category):
    global current_category
    current_category = category
    hide_all_category_frames()
    display_menu_items(category)

# Hide all category frames
def hide_all_category_frames():
    for frame in category_frames:
        frame.pack_forget()

# Display menu items for the selected category
def display_menu_items(category):
    category_frame = category_frames[list(menu.keys()).index(category)]
    category_frame.pack(fill=tk.BOTH, padx=10, pady=5)

    for widget in category_frame.winfo_children():
        widget.destroy()

    for item, details in menu[category].items():
        frame = tk.Frame(category_frame, bg='lightblue', bd=3, relief='ridge')
        frame.pack(pady=5, fill=tk.X)

        img_path = details.get('image')
        img = load_image(img_path)
        if img:
            img_label = tk.Label(frame, image=img)
            img_label.image = img
            img_label.pack(side=tk.LEFT)

        add_button = ttk.Button(frame, text=f"{item}: Rs{details['price']}", command=lambda i=item: add_item(i))
        add_button.pack(side=tk.LEFT, padx=10, pady=5)

# Admin Panel UI
def show_admin_menu():
    admin_frame.pack(fill=tk.BOTH, expand=True)
    add_item_label.pack(pady=5)
    add_item_entry.pack(pady=5)
    add_price_label.pack(pady=5)
    add_price_entry.pack(pady=5)
    category_label.pack(pady=5)
    category_combobox.pack(pady=5)
    category_combobox.bind("<<ComboboxSelected>>", update_custom_category_entry)
    add_button.pack(pady=10)

    remove_item_label.pack(pady=5)
    remove_item_entry.pack(pady=5)
    remove_button.pack(pady=10)

    other_category_label.pack(pady=5)
    other_category_entry.pack(pady=5)
    other_category_entry.pack_forget()

# Update custom category entry
def update_custom_category_entry(event):
    if category_combobox.get() == "Other":
        other_category_entry.pack(pady=5)
    else:
        other_category_entry.pack_forget()

# Add menu item
def add_menu_item():
    item_name = add_item_entry.get().strip()
    item_price = add_price_entry.get().strip()
    category = category_combobox.get()

    if category == "Other":
        category = other_category_entry.get().strip()

    if item_name and item_price and category:
        try:
            price = int(item_price)
            if price < 0:
                raise ValueError("Price cannot be negative.")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive integer for price.")
            return

        if category not in menu:
            menu[category] = {}
        
        image_path = askopenfilename(title="Select Image for Item", filetypes=(("PNG Files", ".png"), ("JPEG Files", ".jpg")))
        if not image_path:
            image_path = ""  # No image if the user didn't choose one

        menu[category][item_name] = {'price': price, 'image': image_path}
        save_menu()  # Save changes after adding an item
        messagebox.showinfo("Success", f"Added {item_name} to {category}.")
        add_item_entry.delete(0, tk.END)
        add_price_entry.delete(0, tk.END)
        category_combobox.set("Select Category")
        other_category_entry.delete(0, tk.END)

# Remove menu item
def remove_menu_item():
    item_name = remove_item_entry.get().strip()
    if item_name:
        for category, items in menu.items():
            if item_name in items:
                del items[item_name]
                save_menu()
                messagebox.showinfo("Success", f"Removed {item_name} from the menu.")
                remove_item_entry.delete(0, tk.END)
                return
        messagebox.showerror("Error", f"{item_name} not found in the menu.")
    else:
        messagebox.showerror("Error", "Please enter the item name to remove.")

# Checkout
def checkout():
    global order_total
    if order_total == 0:
        messagebox.showerror("No Order", "You haven't ordered anything!")
        return

    payment_window = tk.Toplevel(root)
    payment_window.title("Fake Paytm Payment")

    tk.Label(payment_window, text="Amount to Pay: Rs" + str(order_total)).pack(pady=5)
    paytm_id_entry = tk.Entry(payment_window, width=30)
    paytm_id_entry.pack(pady=5)
    tk.Button(payment_window, text="Confirm Payment", command=lambda: confirm_payment(paytm_id_entry.get().strip())).pack(pady=10)

# Confirm payment
def confirm_payment(paytm_id):
    if not paytm_id:
        messagebox.showerror("Error", "Please enter your Paytm ID.")
        return
    messagebox.showinfo("Payment Success", f"Payment of Rs{order_total} is completed using Paytm ID: {paytm_id}.")
    finalize_order()

# Finalize order
def finalize_order():
    global order_total
    feedback = feedback_entry.get().strip()
    qr_data = f"Order: {', '.join(order_items)}\nTotal Amount: Rs{order_total}\nRating: {star_rating}\nFeedback: {feedback}"
    generate_qr_code(qr_data)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("feedback.txt", "a") as feedback_file:
        feedback_file.write(f"Timestamp: {timestamp}\nOrder: {', '.join(order_items)}\nTotal: Rs{order_total}\nFeedback: {feedback}\nRating: {star_rating}\n\n")

    order_history.append({'order_items': order_items, 'total': order_total, 'timestamp': timestamp, 'feedback': feedback, 'rating': star_rating})
    save_order_history()

    messagebox.showinfo("Order Complete", "Your order has been completed and QR code saved.")
    reset_order()

# Generate QR code
def generate_qr_code(order_details):
    qr_img = qrcode.make(order_details)
    qr_img.save("order_qr_code.png")

# Save order history
def save_order_history():
    with open('order_history.json', 'w') as f:
        json.dump(order_history, f)

# Reset order
def reset_order():
    global order_total, star_rating

    order_total = 0
    star_rating = 0
    order_items.clear()

    feedback_entry.delete(0, tk.END)
    update_order_summary()
    hide_all_category_frames()
# Login function
def login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "admin" and password == "admin":
        messagebox.showinfo("Login Successful", "Welcome Admin!")
        login_frame.pack_forget()  # Hide login frame
        show_admin_menu()  # Show admin menu
    elif username == "customer" and password == "customer":
        messagebox.showinfo("Login Successful", "Welcome Customer!")
        login_frame.pack_forget()  # Hide login frame
        create_welcome_label(root)  # Show welcome label
        show_menu()  # Show menu for customers
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# Create welcome label
def create_welcome_label(parent):
    label_frame = tk.Frame(parent)
    label_frame.pack(pady=10)

    text = "☕ Welcome to Dedicated Cafe ☕"
    label_colors = ["#8B4513", "#D2691E", "#CD853F", "#A0522D", "#F5DEB3"]

    for letter in text:
        color = random.choice(label_colors)
        letter_label = tk.Label(label_frame, text=letter, font=("Comic Sans MS", 28, "bold"), fg=color, bg='#f5e3c1')
        letter_label.pack(side=tk.LEFT)  # Pack letters side by side
# Create the main window
root = tk.Tk()
root.title("CAFE Menu")
root.geometry("800x600")
root.configure(bg='#f5e3c1')

# Create login frame
login_frame = tk.Frame(root)
login_frame.pack(pady=50)

username_label = tk.Label(login_frame, text="Username:")
username_label.pack(pady=5)
username_entry = tk.Entry(login_frame)
username_entry.pack(pady=5)

password_label = tk.Label(login_frame, text="Password:")
password_label.pack(pady=5)
password_entry = tk.Entry(login_frame, show='*')
password_entry.pack(pady=5)

login_button = ttk.Button(login_frame, text="Login", command=login)
login_button.pack(pady=10)

# Create main frame for menu
main_frame = tk.Frame(root)

# Create frames for the menu layout
left_frame = tk.Frame(main_frame)
right_frame = tk.Frame(main_frame)

feedback_label = tk.Label(right_frame, text="Feedback:")
feedback_entry = tk.Entry(right_frame, width=30)


checkout_button = ttk.Button(right_frame, text="Checkout", command=checkout)

# Order summary with scrollbar
order_list = tk.Listbox(right_frame, width=50)
order_list.pack(pady=10)

scrollbar = tk.Scrollbar(right_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
order_list.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=order_list.yview)

# Create admin frame
admin_frame = tk.Frame(root)
add_item_label = tk.Label(admin_frame, text="Item Name:")
add_item_entry = tk.Entry(admin_frame)
add_price_label = tk.Label(admin_frame, text="Price:")
add_price_entry = tk.Entry(admin_frame)

# Category dropdown for admin
category_label = tk.Label(admin_frame, text="Category:")
category_combobox = ttk.Combobox(admin_frame, values=list(menu.keys()) + ["Other"])
category_combobox.set("Select Category")

# Entry for custom category
other_category_label = tk.Label(admin_frame, text="Custom Category Name:")
other_category_entry = tk.Entry(admin_frame)

add_button = ttk.Button(admin_frame, text="Add Menu Item", command=add_menu_item)

# Remove item section
remove_item_label = tk.Label(admin_frame, text="Item Name to Remove:")
remove_item_entry = tk.Entry(admin_frame)
remove_button = ttk.Button(admin_frame, text="Remove Menu Item", command=remove_menu_item)

# Run the application
root.mainloop()

