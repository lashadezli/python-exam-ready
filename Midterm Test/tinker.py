import tkinter as tk


def calculate():
    borrowed = int(borrowedentry.get())
    sold = int(sold_entry.get())

    unsold = borrowed - sold
    total_payment = unsold * 200

    if total_payment >= 1000:
        result_label.config(text=f'Amount of $ FOR unsold cars : {total_payment}, company closes!', fg="red")
    else:
        result_label.config(text=f'Amount of $ FOR unsold cars: {total_payment}, company doest not close!', fg="green")

window = tk.Tk()
window.title("Auto Transportatiion")
window.geometry("500x500")

tk.Label(window,text="Enter number of borrowed cars").pack(pady=5)
borrowedentry = tk.Entry(window)
borrowedentry.pack()

tk.Label(window,text="Enter number of sold cars").pack(pady=5)
sold_entry = tk.Entry(window)
sold_entry.pack()

calc_button = tk.Button(window, text= "Calculate total payment", command = calculate)
calc_button.pack(pady=15)

result_label = tk.Label(window, text = "Waiting for input..")
result_label.pack(pady=10)

window.mainloop()


# pyinstaller --onefile tinker.py