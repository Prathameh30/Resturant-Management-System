from tkinter import *
from tkinter import messagebox
import random
import time
import datetime


class RestaurantManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1600x800+0+0")
        self.root.title("Restaurant Management System")
        self.root.configure(background='cadet blue')

        # Login variables
        self.username = StringVar()
        self.password = StringVar()

        # Customer variables
        self.customer_name = StringVar()
        self.customer_contact = StringVar()
        self.bill_no = StringVar()

        # Food items variables
        self.rice = StringVar()
        self.dal = StringVar()
        self.chicken_curry = StringVar()
        self.mutton_curry = StringVar()
        self.fish_curry = StringVar()
        self.ice_cream = StringVar()
        self.tea = StringVar()
        self.coffee = StringVar()
        self.cold_drink = StringVar()

        # Cost variables
        self.cost_of_rice = StringVar()
        self.cost_of_dal = StringVar()
        self.cost_of_chicken = StringVar()
        self.cost_of_mutton = StringVar()
        self.cost_of_fish = StringVar()
        self.cost_of_ice_cream = StringVar()
        self.cost_of_tea = StringVar()
        self.cost_of_coffee = StringVar()
        self.cost_of_cold_drink = StringVar()

        # Total variables
        self.food_cost = StringVar()
        self.drink_cost = StringVar()
        self.dessert_cost = StringVar()
        self.sub_total = StringVar()
        self.tax = StringVar()
        self.total_cost = StringVar()

        # Calculator variables
        self.text_input = StringVar()
        self.operator = ""

        # Initialize variables
        self.init_variables()

        # Create login window first
        self.create_login_window()

    def init_variables(self):
        """Initialize all variables to empty strings"""
        vars_list = [self.rice, self.dal, self.chicken_curry, self.mutton_curry,
                     self.fish_curry, self.ice_cream, self.tea, self.coffee,
                     self.cold_drink, self.cost_of_rice, self.cost_of_dal,
                     self.cost_of_chicken, self.cost_of_mutton, self.cost_of_fish,
                     self.cost_of_ice_cream, self.cost_of_tea, self.cost_of_coffee,
                     self.cost_of_cold_drink, self.food_cost, self.drink_cost,
                     self.dessert_cost, self.sub_total, self.tax, self.total_cost]

        for var in vars_list:
            var.set("0")

    def create_login_window(self):
        """Create login window"""
        self.login_frame = Frame(self.root, bg='cadet blue')
        self.login_frame.place(x=0, y=0, width=1600, height=800)

        # Title
        title_label = Label(self.login_frame, text="Restaurant Management System - Login",
                            font=('times new roman', 30, 'bold'),
                            bg='cadet blue', fg='white')
        title_label.pack(pady=100)

        # Login form
        login_form = Frame(self.login_frame, bg='white', bd=5, relief=RIDGE)
        login_form.place(x=600, y=250, width=400, height=300)

        Label(login_form, text="Username:", font=('arial', 15, 'bold')).grid(row=0, column=0, padx=20, pady=20)
        Entry(login_form, textvariable=self.username, font=('arial', 15)).grid(row=0, column=1, padx=20, pady=20)

        Label(login_form, text="Password:", font=('arial', 15, 'bold')).grid(row=1, column=0, padx=20, pady=20)
        Entry(login_form, textvariable=self.password, font=('arial', 15), show='*').grid(row=1, column=1, padx=20,
                                                                                         pady=20)

        Button(login_form, text="Login", font=('arial', 15, 'bold'),
               bg='green', fg='white', command=self.login).grid(row=2, column=0, columnspan=2, pady=20)

    def login(self):
        """Handle login validation"""
        if self.username.get() == "" or self.password.get() == "":
            messagebox.showerror("Error", "Please enter valid username and password")
        elif self.username.get() == "admin" and self.password.get() == "admin":
            messagebox.showinfo("Success", "Login Successful")
            self.login_frame.destroy()
            self.create_main_window()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def create_main_window(self):
        """Create main application window"""
        # Top frame
        Tops = Frame(self.root, bg="cadet blue", pady=2, width=1600, height=100, relief=RIDGE)
        Tops.pack(side=TOP)

        # Title and time
        localtime = time.asctime(time.localtime(time.time()))

        lblinfo = Label(Tops, font=('arial', 50, 'bold'), text="Restaurant Management System",
                        fg="Steel Blue", bd=10, anchor='w')
        lblinfo.grid(row=0, column=0)

        lblinfo = Label(Tops, font=('arial', 20), text=localtime, fg="Steel Blue", anchor=W)
        lblinfo.grid(row=1, column=0)

        # Main frame
        MainFrame = Frame(self.root, bg='powder blue', bd=20, width=1600, height=700, relief=RIDGE)
        MainFrame.pack(side=BOTTOM)

        # Customer info frame
        Framedetails = Frame(MainFrame, bd=10, width=1350, height=100, padx=20, relief=RIDGE)
        Framedetails.pack(side=BOTTOM)

        # Left frame for menu
        FrameData = Frame(MainFrame, bd=10, width=450, height=400, padx=20, relief=RIDGE)
        FrameData.pack(side=LEFT)

        # Right frame for calculator
        FrameDataRight = Frame(MainFrame, bd=10, width=450, height=400, padx=20, relief=RIDGE)
        FrameDataRight.pack(side=RIGHT)

        # Center frame for bill
        FrameDataCenter = Frame(MainFrame, bd=10, width=450, height=400, padx=20, relief=RIDGE)
        FrameDataCenter.pack(side=RIGHT)

        # Customer details
        self.create_customer_details(Framedetails)

        # Menu items
        self.create_menu_items(FrameData)

        # Calculator
        self.create_calculator(FrameDataRight)

        # Bill area
        self.create_bill_area(FrameDataCenter)

        # Generate random bill number
        x = random.randint(1000, 9999)
        self.bill_no.set(str(x))

    def create_customer_details(self, frame):
        """Create customer details section"""
        Label(frame, font=('arial', 16, 'bold'), text="Bill Number:", bd=7, anchor="w").grid(row=0, column=0)
        Entry(frame, font=('arial', 16, 'bold'), textvariable=self.bill_no, bd=7,
              insertwidth=4, bg="powder blue", justify='right').grid(row=0, column=1)

        Label(frame, font=('arial', 16, 'bold'), text="Customer Name:", bd=7, anchor="w").grid(row=0, column=2)
        Entry(frame, font=('arial', 16, 'bold'), textvariable=self.customer_name, bd=7,
              insertwidth=4, bg="powder blue", justify='right').grid(row=0, column=3)

        Label(frame, font=('arial', 16, 'bold'), text="Customer Contact:", bd=7, anchor="w").grid(row=1, column=0)
        Entry(frame, font=('arial', 16, 'bold'), textvariable=self.customer_contact, bd=7,
              insertwidth=4, bg="powder blue", justify='right').grid(row=1, column=1)

        Label(frame, font=('arial', 16, 'bold'), text="Date:", bd=7, anchor="w").grid(row=1, column=2)
        Entry(frame, font=('arial', 16, 'bold'), text=datetime.datetime.now().date(), bd=7,
              insertwidth=4, bg="powder blue", justify='right').grid(row=1, column=3)

    def create_menu_items(self, frame):
        """Create menu items section"""
        Label(frame, font=('arial', 16, 'bold'), text="MENU ITEMS",
              fg="Steel Blue", anchor="w").grid(row=0, column=0, columnspan=3)

        # Food items
        Label(frame, font=('arial', 14, 'bold'), text="Rice:", anchor="w").grid(row=1, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.rice, bd=6,
              width=8, justify='left').grid(row=1, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Dal:", anchor="w").grid(row=2, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.dal, bd=6,
              width=8, justify='left').grid(row=2, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Chicken Curry:", anchor="w").grid(row=3, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.chicken_curry, bd=6,
              width=8, justify='left').grid(row=3, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Mutton Curry:", anchor="w").grid(row=4, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.mutton_curry, bd=6,
              width=8, justify='left').grid(row=4, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Fish Curry:", anchor="w").grid(row=5, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.fish_curry, bd=6,
              width=8, justify='left').grid(row=5, column=1)

        # Beverages
        Label(frame, font=('arial', 14, 'bold'), text="Tea:", anchor="w").grid(row=6, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.tea, bd=6,
              width=8, justify='left').grid(row=6, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Coffee:", anchor="w").grid(row=7, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.coffee, bd=6,
              width=8, justify='left').grid(row=7, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Cold Drink:", anchor="w").grid(row=8, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.cold_drink, bd=6,
              width=8, justify='left').grid(row=8, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Ice Cream:", anchor="w").grid(row=9, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.ice_cream, bd=6,
              width=8, justify='left').grid(row=9, column=1)

        # Buttons
        Button(frame, bd=5, fg="black", font=('arial', 12, 'bold'), width=10,
               text="TOTAL", bg="cadet blue", command=self.total_cost_calculation).grid(row=10, column=0)

        Button(frame, bd=5, fg="black", font=('arial', 12, 'bold'), width=10,
               text="RESET", bg="cadet blue", command=self.reset).grid(row=10, column=1)

        Button(frame, bd=5, fg="black", font=('arial', 12, 'bold'), width=10,
               text="EXIT", bg="cadet blue", command=self.qexit).grid(row=11, column=0)

        Button(frame, bd=5, fg="black", font=('arial', 12, 'bold'), width=10,
               text="PRICE", bg="cadet blue", command=self.price_list).grid(row=11, column=1)

    def create_calculator(self, frame):
        """Create calculator section"""
        Label(frame, font=('arial', 16, 'bold'), text="CALCULATOR",
              fg="Steel Blue", anchor="w").grid(row=0, column=0, columnspan=4)

        self.txtdisplay = Entry(frame, font=('arial', 20, 'bold'), textvariable=self.text_input,
                                bd=5, insertwidth=7, bg="white", justify='right')
        self.txtdisplay.grid(row=1, column=0, columnspan=4)

        # Calculator buttons
        self.create_calculator_buttons(frame)

    def create_calculator_buttons(self, frame):
        """Create calculator buttons"""
        # Row 2
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="7", bg="powder blue", command=lambda: self.btn_click(7)).grid(row=2, column=0)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="8", bg="powder blue", command=lambda: self.btn_click(8)).grid(row=2, column=1)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="9", bg="powder blue", command=lambda: self.btn_click(9)).grid(row=2, column=2)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="+", bg="powder blue", command=lambda: self.btn_click('+')).grid(row=2, column=3)

        # Row 3
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="4", bg="powder blue", command=lambda: self.btn_click(4)).grid(row=3, column=0)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="5", bg="powder blue", command=lambda: self.btn_click(5)).grid(row=3, column=1)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="6", bg="powder blue", command=lambda: self.btn_click(6)).grid(row=3, column=2)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="-", bg="powder blue", command=lambda: self.btn_click('-')).grid(row=3, column=3)

        # Row 4
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="1", bg="powder blue", command=lambda: self.btn_click(1)).grid(row=4, column=0)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="2", bg="powder blue", command=lambda: self.btn_click(2)).grid(row=4, column=1)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="3", bg="powder blue", command=lambda: self.btn_click(3)).grid(row=4, column=2)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="*", bg="powder blue", command=lambda: self.btn_click('*')).grid(row=4, column=3)

        # Row 5
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="0", bg="powder blue", command=lambda: self.btn_click(0)).grid(row=5, column=0)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="C", bg="powder blue", command=self.clear_display).grid(row=5, column=1)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="=", bg="powder blue", command=self.equals).grid(row=5, column=2)
        Button(frame, padx=16, pady=8, bd=8, fg="black", font=('arial', 20, 'bold'),
               text="/", bg="powder blue", command=lambda: self.btn_click('/')).grid(row=5, column=3)

    def create_bill_area(self, frame):
        """Create bill area section"""
        Label(frame, font=('arial', 16, 'bold'), text="COST",
              fg="Steel Blue", anchor="w").grid(row=0, column=0, columnspan=3)

        Label(frame, font=('arial', 14, 'bold'), text="Food Cost:", anchor="w").grid(row=1, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.food_cost, bd=6,
              width=14, justify='left').grid(row=1, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Drinks Cost:", anchor="w").grid(row=2, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.drink_cost, bd=6,
              width=14, justify='left').grid(row=2, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Dessert Cost:", anchor="w").grid(row=3, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.dessert_cost, bd=6,
              width=14, justify='left').grid(row=3, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Sub Total:", anchor="w").grid(row=4, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.sub_total, bd=6,
              width=14, justify='left').grid(row=4, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Tax:", anchor="w").grid(row=5, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.tax, bd=6,
              width=14, justify='left').grid(row=5, column=1)

        Label(frame, font=('arial', 14, 'bold'), text="Total Cost:", anchor="w").grid(row=6, column=0)
        Entry(frame, font=('arial', 14, 'bold'), textvariable=self.total_cost, bd=6,
              width=14, justify='left').grid(row=6, column=1)

        Button(frame, bd=5, fg="black", font=('arial', 12, 'bold'), width=10,
               text="RECEIPT", bg="cadet blue", command=self.receipt).grid(row=7, column=0, columnspan=2)

    # Calculator functions
    def btn_click(self, numbers):
        self.operator = self.operator + str(numbers)
        self.text_input.set(self.operator)

    def clear_display(self):
        self.operator = ""
        self.text_input.set("")

    def equals(self):
        try:
            sumup = str(eval(self.operator))
            self.text_input.set(sumup)
            self.operator = ""
        except:
            messagebox.showerror("Error", "Invalid calculation")

    # Main functions
    def total_cost_calculation(self):
        """Calculate total cost"""
        try:
            # Food prices
            food_prices = {
                'rice': 25, 'dal': 30, 'chicken_curry': 150,
                'mutton_curry': 200, 'fish_curry': 120
            }

            # Drink prices
            drink_prices = {
                'tea': 15, 'coffee': 20, 'cold_drink': 25
            }

            # Dessert prices
            dessert_prices = {
                'ice_cream': 50
            }

            # Calculate food cost
            food_total = 0
            food_items = [self.rice, self.dal, self.chicken_curry, self.mutton_curry, self.fish_curry]
            food_names = ['rice', 'dal', 'chicken_curry', 'mutton_curry', 'fish_curry']

            for i, item in enumerate(food_items):
                if item.get() != "0" and item.get() != "":
                    food_total += int(item.get()) * food_prices[food_names[i]]

            self.food_cost.set("Rs. " + str(food_total))

            # Calculate drink cost
            drink_total = 0
            drink_items = [self.tea, self.coffee, self.cold_drink]
            drink_names = ['tea', 'coffee', 'cold_drink']

            for i, item in enumerate(drink_items):
                if item.get() != "0" and item.get() != "":
                    drink_total += int(item.get()) * drink_prices[drink_names[i]]

            self.drink_cost.set("Rs. " + str(drink_total))

            # Calculate dessert cost
            dessert_total = 0
            if self.ice_cream.get() != "0" and self.ice_cream.get() != "":
                dessert_total = int(self.ice_cream.get()) * dessert_prices['ice_cream']

            self.dessert_cost.set("Rs. " + str(dessert_total))

            # Calculate subtotal
            subtotal = food_total + drink_total + dessert_total
            self.sub_total.set("Rs. " + str(subtotal))

            # Calculate tax (10%)
            tax_amount = subtotal * 0.10
            self.tax.set("Rs. " + str(round(tax_amount, 2)))

            # Calculate total
            total = subtotal + tax_amount
            self.total_cost.set("Rs. " + str(round(total, 2)))

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

    def receipt(self):
        """Generate receipt"""
        if self.customer_name.get() == "" or self.customer_contact.get() == "":
            messagebox.showerror("Error", "Customer details are required")
        else:
            self.txtreceipt = Toplevel()
            self.txtreceipt.title("Receipt")
            self.txtreceipt.geometry("400x600+0+0")

            receipt_text = Text(self.txtreceipt, height=35, width=50, bd=16)
            receipt_text.pack()

            receipt_content = f"""
            =====================================
            RESTAURANT MANAGEMENT SYSTEM
            =====================================
            Bill Number: {self.bill_no.get()}
            Customer: {self.customer_name.get()}
            Contact: {self.customer_contact.get()}
            Date: {datetime.datetime.now().date()}
            Time: {datetime.datetime.now().strftime("%H:%M:%S")}
            =====================================
            ITEMS                    QTY   PRICE
            =====================================
            """

            if self.rice.get() != "0":
                receipt_content += f"Rice                     {self.rice.get()}     Rs.{int(self.rice.get()) * 25}\n"
            if self.dal.get() != "0":
                receipt_content += f"Dal                      {self.dal.get()}     Rs.{int(self.dal.get()) * 30}\n"
            if self.chicken_curry.get() != "0":
                receipt_content += f"Chicken Curry            {self.chicken_curry.get()}     Rs.{int(self.chicken_curry.get()) * 150}\n"
            if self.mutton_curry.get() != "0":
                receipt_content += f"Mutton Curry             {self.mutton_curry.get()}     Rs.{int(self.mutton_curry.get()) * 200}\n"
            if self.fish_curry.get() != "0":
                receipt_content += f"Fish Curry               {self.fish_curry.get()}     Rs.{int(self.fish_curry.get()) * 120}\n"
            if self.tea.get() != "0":
                receipt_content += f"Tea                      {self.tea.get()}     Rs.{int(self.tea.get()) * 15}\n"
            if self.coffee.get() != "0":
                receipt_content += f"Coffee                   {self.coffee.get()}     Rs.{int(self.coffee.get()) * 20}\n"
            if self.cold_drink.get() != "0":
                receipt_content += f"Cold Drink               {self.cold_drink.get()}     Rs.{int(self.cold_drink.get()) * 25}\n"
            if self.ice_cream.get() != "0":
                receipt_content += f"Ice Cream                {self.ice_cream.get()}     Rs.{int(self.ice_cream.get()) * 50}\n"

            receipt_content += f"""
            =====================================
            Food Cost:               {self.food_cost.get()}
            Drinks Cost:             {self.drink_cost.get()}
            Dessert Cost:            {self.dessert_cost.get()}
            Sub Total:               {self.sub_total.get()}
            Tax:                     {self.tax.get()}
            =====================================
            TOTAL COST:              {self.total_cost.get()}
            =====================================
            Thank you for your visit!
            =====================================
            """

            receipt_text.insert(END, receipt_content)

    def reset(self):
        """Reset all fields"""
        self.init_variables()
        self.customer_name.set("")
        self.customer_contact.set("")
        x = random.randint(1000, 9999)
        self.bill_no.set(str(x))
        self.text_input.set("")
        self.operator = ""

    def qexit(self):
        """Exit application"""
        self.root.destroy()

    def price_list(self):
        """Display price list"""
        price_window = Toplevel()
        price_window.geometry("400x400+0+0")
        price_window.title("Price List")
        price_window.configure(background='white')

        Label(price_window, font=('arial', 16, 'bold'), text="PRICE LIST",
              bg="white", fg="red").grid(row=0, column=0, columnspan=2, pady=10)

        items = [
            ("Rice", "Rs. 25"),
            ("Dal", "Rs. 30"),
            ("Chicken Curry", "Rs. 150"),
            ("Mutton Curry", "Rs. 200"),
            ("Fish Curry", "Rs. 120"),
            ("Tea", "Rs. 15"),
            ("Coffee", "Rs. 20"),
            ("Cold Drink", "Rs. 25"),
            ("Ice Cream", "Rs. 50")
        ]

        for i, (item, price) in enumerate(items, start=1):
            Label(price_window, font=('arial', 12, 'bold'), text=item,
                  bg="white", fg="black", anchor="w").grid(row=i, column=0, sticky="w", padx=20)
            Label(price_window, font=('arial', 12, 'bold'), text=price,
                  bg="white", fg="red", anchor="w").grid(row=i, column=1, sticky="w", padx=20)


# Main execution
if __name__ == '__main__':
    root = Tk()
    app = RestaurantManagementSystem(root)
    root.mainloop()
