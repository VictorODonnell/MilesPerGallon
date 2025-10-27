import tkinter as tk

root = tk.Tk()
root.title("Gas Mileage Calculator")

tk.Label(root, text = "Gallons:").grid(row=0, column=0)
tk.Label(root, text = "Miles:").grid(row=1, column=0)
gallons_entry = tk.Entry(root)
gallons_entry.grid(row=0, column=1)

def calculate_mpg():
    gallons = float(gallons_entry.get())
    miles = float(gallons_entry.get())
    mpg = miles / gallons
    result_label.config(text=f"MPG; {mpg:.2f}")

tk.Button(root, text= "Calculate MPG", command = calculate_mpg).grid(row=2,column=0, columnspan=2)


result_label = tk.Label(root, text= "")
result_label.grid(row=3, column=0, columnspan = 2)

root.mainloop()
