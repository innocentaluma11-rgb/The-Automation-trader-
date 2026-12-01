# ============================================================
# TFX RISK MANAGEMENT + R-MULTIPLE CALCULATOR
# Pydroid 3 | Account currency: USD
# ============================================================

import tkinter as tk
from tkinter import messagebox


# 1. CONSTANTS: fixed risk rules
DAILY_DD = 0.03       # 3% daily drawdown
WEEKLY_DD = 0.06      # 6% weekly drawdown
MONTHLY_DD = 0.10     # 10% monthly drawdown


# 2. USER INPUTS are read from the GUI inside calculate()


# 3. FUNCTION: calculate all risk and reward values
def calculate():

    try:
        # Read the six user inputs and convert text to numbers
        original_deposit = float(deposit_input.get())
        current_balance = float(balance_input.get())
        risk_per_trade = float(risk_input.get())
        target_profit = float(target_input.get())
        week_start_balance = float(week_input.get())
        month_start_balance = float(month_input.get())

        # Check that the account starting balances are valid
        if original_deposit <= 0 or week_start_balance <= 0 or month_start_balance <= 0:
            messagebox.showerror("Input error", "Starting balances must be greater than zero.")
            return

        if current_balance < 0 or risk_per_trade <= 0 or target_profit < 0:
            messagebox.showerror("Input error", "Balance cannot be negative; risk must be positive; target cannot be negative.")
            return

        # ACCOUNT CALCULATIONS
        total_loss = original_deposit - current_balance
        current_dd = (total_loss / original_deposit) * 100

        # DRAWDOWN LIMITS
        daily_limit = current_balance * DAILY_DD
        weekly_limit = week_start_balance * WEEKLY_DD
        monthly_limit = month_start_balance * MONTHLY_DD

        # LOSSES ALREADY TAKEN
        weekly_loss = max(0, week_start_balance - current_balance)
        monthly_loss = max(0, month_start_balance - current_balance)

        # REMAINING ALLOWANCES
        weekly_remaining = max(0, weekly_limit - weekly_loss)
        monthly_remaining = max(0, monthly_limit - monthly_loss)

        # Original formula: daily remaining equals the full daily limit.
        # Daily starting balance/loss inputs are not included in this version.
        daily_remaining = daily_limit

        # RISK PER TRADE
        risk_percentage = (risk_per_trade / current_balance) * 100 if current_balance > 0 else 0

        # R-MULTIPLE
        rr = target_profit / risk_per_trade
        five_r_target = risk_per_trade * 5

        # Number of equal-sized losses equal to the daily limit
        daily_loss_count = daily_limit / risk_per_trade

        # Prepare the results as readable text
        results = (
            "TFX RISK MANAGEMENT RESULTS\n"
            "================================================\n\n"
            "ACCOUNT\n"
            "------------------------------------------------\n"
            f"Original Deposit:       ${original_deposit:,.2f}\n"
            f"Current Balance:        ${current_balance:,.2f}\n"
            f"Total Loss:             ${total_loss:,.2f}\n"
            f"Current Drawdown:       {current_dd:.2f}%\n\n"
            "RISK PER TRADE\n"
            "------------------------------------------------\n"
            f"Risk Per Trade:         ${risk_per_trade:,.2f}\n"
            f"Risk % of Balance:      {risk_percentage:.4f}%\n\n"
            "DRAWDOWN LIMITS\n"
            "------------------------------------------------\n"
            f"Daily Limit (3%):       ${daily_limit:,.2f}\n"
            f"Weekly Limit (6%):      ${weekly_limit:,.2f}\n"
            f"Monthly Limit (10%):    ${monthly_limit:,.2f}\n\n"
            "REMAINING DRAWDOWN\n"
            "------------------------------------------------\n"
            f"Daily Remaining:        ${daily_remaining:,.2f}\n"
            f"Weekly Remaining:       ${weekly_remaining:,.2f}\n"
            f"Monthly Remaining:      ${monthly_remaining:,.2f}\n\n"
            "R-MULTIPLE\n"
            "------------------------------------------------\n"
            f"Risk:                   ${risk_per_trade:,.2f}\n"
            f"Target Profit:          ${target_profit:,.2f}\n"
            f"R-Multiple:             {rr:.4f}R\n"
            f"Rounded R-Multiple:     {rr:.2f}R\n"
            f"5R Target:              ${five_r_target:,.2f}\n\n"
            "DAILY LOSS CAPACITY\n"
            "------------------------------------------------\n"
            f"Daily Limit / Risk:     {daily_loss_count:.2f} losses\n\n"
            "================================================\n"
            "TFX - THE AUTOMATION TRADER"
        )

        # Show results in the results box
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, results)

    except ValueError:
        # Show an error if a box is empty or contains non-numeric text
        messagebox.showerror("Input error", "Please enter valid numbers in all six input boxes.")


# 4. FUNCTION: clear all inputs and results
def clear():

    for box in (deposit_input, balance_input, risk_input,
                target_input, week_input, month_input):
        box.delete(0, tk.END)

    result_box.delete("1.0", tk.END)


# 5. GUI: create the app window
window = tk.Tk()
window.title("TFX Risk Management + RR Calculator")
window.geometry("420x850")

tk.Label(
    window,
    text="TFX RISK MANAGEMENT + RR CALCULATOR",
    font=("Arial", 14, "bold")
).pack(pady=12)


# GUI INPUT: original deposit
tk.Label(window, text="Original Account Deposit ($)").pack()
deposit_input = tk.Entry(window, font=("Arial", 12), justify="center")
deposit_input.pack(pady=3)
deposit_input.insert(0, "200000")


# GUI INPUT: current balance
tk.Label(window, text="Current Account Balance ($)").pack()
balance_input = tk.Entry(window, font=("Arial", 12), justify="center")
balance_input.pack(pady=3)
balance_input.insert(0, "198540")


# GUI INPUT: risk per trade
tk.Label(window, text="Risk Per Trade ($)").pack()
risk_input = tk.Entry(window, font=("Arial", 12), justify="center")
risk_input.pack(pady=3)
risk_input.insert(0, "42")


# GUI INPUT: target profit
tk.Label(window, text="Target Profit ($)").pack()
target_input = tk.Entry(window, font=("Arial", 12), justify="center")
target_input.pack(pady=3)
target_input.insert(0, "160")


# GUI INPUT: weekly starting balance
tk.Label(window, text="Balance at Beginning of Week ($)").pack()
week_input = tk.Entry(window, font=("Arial", 12), justify="center")
week_input.pack(pady=3)
week_input.insert(0, "200000")


# GUI INPUT: monthly starting balance
tk.Label(window, text="Balance at Beginning of Month ($)").pack()
month_input = tk.Entry(window, font=("Arial", 12), justify="center")
month_input.pack(pady=3)
month_input.insert(0, "200000")


# BUTTON: run the calculate() function
tk.Button(
    window,
    text="CALCULATE",
    command=calculate,
    font=("Arial", 12, "bold"),
    width=20
).pack(pady=10)


# BUTTON: run the clear() function
tk.Button(
    window,
    text="CLEAR",
    command=clear,
    width=20
).pack(pady=3)


# RESULTS: calculated values appear here
result_box = tk.Text(window, height=19, width=48, font=("Courier", 9))
result_box.pack(padx=10, pady=12)


# Keep the app open and wait for button clicks
window.mainloop()
