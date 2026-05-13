import matplotlib.pyplot as plt

# --- PREPARATION ---
# Just some basic lists to plot
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
revenue = [200, 450, 300, 600, 550]
costs = [150, 200, 250, 300, 350]

# --- PHASE 1: THE CANVAS ---
# Stretches the window to 10 inches wide, 5 inches tall
plt.figure(figsize=(10, 5))

# --- PHASE 2 & 3: THE CHARTS & THE PAINT ---
# Plotting a Line Chart with all the stylings
plt.plot(months, revenue,
         color='green',          # Line color
         linestyle='--',         # Dashed line
         linewidth=2,            # Thicker line
         marker='o',             # Puts a dot at every data point
         label='Revenue Line')   # MANDATORY if you want a legend later!

# Plotting a Bar Chart on the exact same canvas
plt.bar(months, costs,
        color='red',             # Bar color
        alpha=0.5,               # Makes the bars 50% see-through
        edgecolor='black',       # Puts a black border around the bars
        label='Cost Bars')       # Label for the legend

# --- PHASE 4: LABELS & TEXT ---
plt.title("Company Finances: Revenue vs Costs")
plt.xlabel("Months of the Year")
plt.ylabel("Money (in Lari)")

# Tilts the month names 45 degrees so they don't overlap
plt.xticks(rotation=45)

# Shows the key (Uses the 'label=' we wrote in Phase 2)
plt.legend()

# --- PHASE 5: THE FINISHING TOUCHES ---
# Draws a background grid, but only horizontal lines ('y')
plt.grid(True, axis='y', linestyle=':')

# Magically fixes spacing so the tilted words don't get cut off
plt.tight_layout()

# Saves the picture to your folder (MUST be before plt.show!)
plt.savefig("financial_report.png")

# Opens the window to reveal the masterpiece
plt.show()