# ============================================================
# TFX PORTFOLIO ENGINE + RISK MANAGEMENT + R-MULTIPLE CALCULATOR
# Pydroid 3 | Account currency: USD
# ============================================================

import tkinter as tk
from tkinter import messagebox


# 1. CONSTANTS: fixed risk rules
DAILY_DD = 0.03       # 3% of daily opening balance
WEEKLY_DD = 0.06      # 6% of weekly opening balance
MONTHLY_DD = 0.10     # 10% of monthly opening balance


# 2. HELPER FUNCTION: detect whether the portfolio gained or lost
def detect_performance(reference_balance, current_balance):
    difference = current_balance - reference_balance

    if difference > 0:
        status = "GAIN"
    elif difference < 0:
        status = "LOSS"
    else:
        status = "BREAKEVEN"

    percentage = (difference / reference_balance) * 100

    return status, difference, percentage


# 3. FUNCTION: calculate portfolio performance and risk
def calculate():
    try:
        # Read GUI inputs and convert text into numbers
        initial_balance = float(initial_input.get())
        current_balance = float(current_input.get())
        daily_start_balance = float(daily_input.get())
        weekly_start_balance = float(weekly_input.get())
        monthly_start_balance = float(monthly_input.get())
        risk_per_trade = float(risk_input.get())
        target_profit = float(target_input.get())

        # Validate the reference balances
        if min(initial_balance, daily_start_balance,
               weekly_start_balance, monthly_start_balance) <= 0:
            messagebox.showerror(
                "Input error",
                "Initial, daily, weekly and monthly starting balances must be above zero."
            )
            return

        if current_balance < 0 or risk_per_trade <= 0 or target_profit < 0:
            messagebox.showerror(
                "Input error",
                "Current balance cannot be negative. Risk must be above zero. Target cannot be negative."
            )
            return

        # ----------------------------------------------------
        # A. PORTFOLIO ENGINE: detect gain, loss or breakeven
        # ----------------------------------------------------
        overall_status, overall_change, overall_percent = detect_performance(
            initial_balance, current_balance
        )

        daily_status, daily_change, daily_percent = detect_performance(
            daily_start_balance, current_balance
        )

        weekly_status, weekly_change, weekly_percent = detect_performance(
            weekly_start_balance, current_balance
        )

        monthly_status, monthly_change, monthly_percent = detect_performance(
            monthly_start_balance, current_balance
        )

        # ----------------------------------------------------
        # B. DRAWDOWN LIMITS
        # Limits are based on each period's opening balance.
        # ----------------------------------------------------
        daily_limit = daily_start_balance * DAILY_DD
        weekly_limit = weekly_start_balance * WEEKLY_DD
        monthly_limit = monthly_start_balance * MONTHLY_DD

        # Count only losses as drawdown used.
        # A gain does not create a negative loss or extra allowance.
        daily_loss_used = max(0, daily_start_balance - current_balance)
        weekly_loss_used = max(0, weekly_start_balance - current_balance)
        monthly_loss_used = max(0, monthly_start_balance - current_balance)

        # Remaining loss allowance cannot fall below zero.
        daily_remaining = max(0, daily_limit - daily_loss_used)
        weekly_remaining = max(0, weekly_limit - weekly_loss_used)
        monthly_remaining = max(0, monthly_limit - monthly_loss_used)

        # Check whether a drawdown limit has been reached or exceeded.
        daily_limit_status = (
            "LIMIT BREACHED" if daily_loss_used >= daily_limit
            else "WITHIN LIMIT"
        )
        weekly_limit_status = (
            "LIMIT BREACHED" if weekly_loss_used >= weekly_limit
            else "WITHIN LIMIT"
        )
        monthly_limit_status = (
            "LIMIT BREACHED" if monthly_loss_used >= monthly_limit
            else "WITHIN LIMIT"
        )

        # ----------------------------------------------------
        # C. RISK PER TRADE
        # ----------------------------------------------------
        risk_percentage = (
            risk_per_trade / current_balance * 100
            if current_balance > 0 else 0
        )

        # ----------------------------------------------------
        # D. R-MULTIPLE
        # ----------------------------------------------------
        r_multiple = target_profit / risk_per_trade
        five_r_target = risk_per_trade * 5

        # Number of full equal-sized losses that fit in the
        # daily drawdown limit (rounded down).
        daily_loss_capacity = int(daily_limit // risk_per_trade)

        # ----------------------------------------------------
        # E. DISPLAY THE RESULTS
        # ----------------------------------------------------
        results = (
            "TFX PORTFOLIO ENGINE — RESULTS\n"
            "====================================================\n\n"

            "1. OVERALL PORTFOLIO PERFORMANCE\n"
            "----------------------------------------------------\n"
            f"Initial Balance:          ${initial_balance:,.2f}\n"
            f"Current Balance:          ${current_balance:,.2f}\n"
            f"Portfolio Status:         {overall_status}\n"
            f"Net Gain / Loss:          ${overall_change:+,.2f}\n"
            f"Performance:              {overall_percent:+.2f}%\n\n"

            "2. DAILY PERFORMANCE\n"
            "----------------------------------------------------\n"
            f"Daily Opening Balance:    ${daily_start_balance:,.2f}\n"
            f"Daily Status:             {daily_status}\n"
            f"Daily Gain / Loss:        ${daily_change:+,.2f}\n"
            f"Daily Performance:        {daily_percent:+.2f}%\n\n"

            "3. WEEKLY PERFORMANCE\n"
            "----------------------------------------------------\n"
            f"Weekly Opening Balance:   ${weekly_start_balance:,.2f}\n"
            f"Weekly Status:            {weekly_status}\n"
            f"Weekly Gain / Loss:       ${weekly_change:+,.2f}\n"
            f"Weekly Performance:       {weekly_percent:+.2f}%\n\n"

            "4. MONTHLY PERFORMANCE\n"
            "----------------------------------------------------\n"
            f"Monthly Opening Balance:  ${monthly_start_balance:,.2f}\n"
            f"Monthly Status:           {monthly_status}\n"
            f"Monthly Gain / Loss:      ${monthly_change:+,.2f}\n"
            f"Monthly Performance:      {monthly_percent:+.2f}%\n\n"

            "5. DRAWDOWN CONTROL\n"
            "----------------------------------------------------\n"
            f"Daily Limit (3%):         ${daily_limit:,.2f}\n"
            f"Daily Loss Used:          ${daily_loss_used:,.2f}\n"
            f"Daily Remaining:          ${daily_remaining:,.2f}\n"
            f"Daily Control:            {daily_limit_status}\n\n"
            f"Weekly Limit (6%):        ${weekly_limit:,.2f}\n"
            f"Weekly Loss Used:         ${weekly_loss_used:,.2f}\n"
            f"Weekly Remaining:         ${weekly_remaining:,.2f}\n"
            f"Weekly Control:           {weekly_limit_status}\n\n"
            f"Monthly Limit (10%):      ${monthly_limit:,.2f}\n"
            f"Monthly Loss Used:        ${monthly_loss_used:,.2f}\n"
            f"Monthly Remaining:        ${monthly_remaining:,.2f}\n"
            f"Monthly Control:          {monthly_limit_status}\n\n"

            "6. RISK PER TRADE\n"
            "----------------------------------------------------\n"
            f"Risk Per Trade:           ${risk_per_trade:,.2f}\n"
            f"Risk as % of Balance:     {risk_percentage:.4f}%\n\n"

            "7. R-MULTIPLE\n"
            "----------------------------------------------------\n"
            f"Risk Amount (1R):         ${risk_per_trade:,.2f}\n"
            f"Target Profit:            ${target_profit:,.2f}\n"
            f"R-Multiple:               {r_multiple:.2f}R\n"
            f"5R Profit Target:         ${five_r_target:,.2f}\n\n"

            "8. DAILY LOSS CAPACITY\n"
            "----------------------------------------------------\n"
            f"Full losses within limit: {daily_loss_capacity}\n"
            f"Risk per loss:            ${risk_per_trade:,.2f}\n\n"

            "====================================================\n"
            "TFX — THE AUTOMATION TRADER"
        )

        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, results)

    except ValueError:
        messagebox.showerror(
            "Input error",
            "Please enter valid numbers in all seven input boxes."
        )


# 4. FUNCTION: clear all input boxes and results
def clear():
    for box in (
        initial_input, current_input, daily_input,
        weekly_input, monthly_input, risk_input, target_input
    ):
        box.delete(0, tk.END)

    result_box.delete("1.0", tk.END)


# 5. GUI: create the application window
window = tk.Tk()
window.title("TFX Portfolio & Risk Engine")
window.geometry("460x950")

tk.Label(
    window,
    text="TFX PORTFOLIO + RISK ENGINE",
    font=("Arial", 15, "bold")
).pack(pady=10)


# GUI INPUT 1: original account balance
tk.Label(window, text="Initial Account Balance ($)").pack()
initial_input = tk.Entry(window, font=("Arial", 12), justify="center")
initial_input.pack(pady=3)
initial_input.insert(0, "5000")


# GUI INPUT 2: latest account balance
tk.Label(window, text="Current Account Balance ($)").pack()
current_input = tk.Entry(window, font=("Arial", 12), justify="center")
current_input.pack(pady=3)
current_input.insert(0, "5500")


# GUI INPUT 3: balance at the beginning of the day
tk.Label(window, text="Daily Opening Balance ($)").pack()
daily_input = tk.Entry(window, font=("Arial", 12), justify="center")
daily_input.pack(pady=3)
daily_input.insert(0, "5500")


# GUI INPUT 4: balance at the beginning of the week
tk.Label(window, text="Weekly Opening Balance ($)").pack()
weekly_input = tk.Entry(window, font=("Arial", 12), justify="center")
weekly_input.pack(pady=3)
weekly_input.insert(0, "5500")


# GUI INPUT 5: balance at the beginning of the month
tk.Label(window, text="Monthly Opening Balance ($)").pack()
monthly_input = tk.Entry(window, font=("Arial", 12), justify="center")
monthly_input.pack(pady=3)
monthly_input.insert(0, "5000")


# GUI INPUT 6: money risked on one trade
tk.Label(window, text="Risk Per Trade ($)").pack()
risk_input = tk.Entry(window, font=("Arial", 12), justify="center")
risk_input.pack(pady=3)
risk_input.insert(0, "42")


# GUI INPUT 7: expected profit at the target
tk.Label(window, text="Target Profit ($)").pack()
target_input = tk.Entry(window, font=("Arial", 12), justify="center")
target_input.pack(pady=3)
target_input.insert(0, "160")


# BUTTON: calculate all results
tk.Button(
    window,
    text="CALCULATE PORTFOLIO",
    command=calculate,
    font=("Arial", 12, "bold"),
    width=25
).pack(pady=9)


# BUTTON: clear all fields
tk.Button(
    window,
    text="CLEAR",
    command=clear,
    width=25
).pack(pady=3)


# RESULTS: display calculations
result_box = tk.Text(
    window,
    height=30,
    width=53,
    font=("Courier", 9)
)
result_box.pack(padx=8, pady=10)


# Keep the GUI running and listen for button clicks
window.mainloop()
