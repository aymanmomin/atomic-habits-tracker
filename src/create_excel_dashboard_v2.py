"""
Create Atomic Habits Dashboard in Excel using xlsxwriter
More reliable chart creation and better compatibility
"""

import pandas as pd
import xlsxwriter
from datetime import datetime

print("=" * 70)
print("Creating Excel Dashboard with xlsxwriter")
print("=" * 70)

# Load data
df = pd.read_csv('../data/habits_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df = df.fillna('')  # Replace NaN with empty string

# Create workbook with NaN handling
wb = xlsxwriter.Workbook('../Atomic_Habits_Dashboard_v2.xlsx', {
                         'nan_inf_to_errors': True})

# Define formats
header_format = wb.add_format({
    'bold': True,
    'bg_color': '#2E86AB',
    'font_color': 'white',
    'align': 'center',
    'valign': 'vcenter',
    'border': 1
})

title_format = wb.add_format({
    'bold': True,
    'font_size': 16,
    'font_color': '#2E86AB',
    'align': 'center'
})

subtitle_format = wb.add_format({
    'bold': True,
    'font_size': 14,
    'font_color': '#2E86AB'
})

label_format = wb.add_format({
    'bold': True,
    'align': 'left'
})

percent_format = wb.add_format({'num_format': '0.0"%"'})
currency_format = wb.add_format({'num_format': '$#,##0.00'})

# Color formats for heatmap
excellent_format = wb.add_format(
    {'bg_color': '#06D6A0', 'align': 'center', 'num_format': '0.0"%"'})
good_format = wb.add_format(
    {'bg_color': '#4ECDC4', 'align': 'center', 'num_format': '0.0"%"'})
fair_format = wb.add_format(
    {'bg_color': '#FFD166', 'align': 'center', 'num_format': '0.0"%"'})
needs_work_format = wb.add_format(
    {'bg_color': '#FFA07A', 'align': 'center', 'num_format': '0.0"%"'})
poor_format = wb.add_format(
    {'bg_color': '#EF476F', 'align': 'center', 'num_format': '0.0"%"'})

# ==================== SHEET 1: RAW DATA ====================
print("\n✅ Creating Data sheet...")
ws_data = wb.add_worksheet('Data')

# Write headers
for col_num, value in enumerate(df.columns.values):
    ws_data.write(0, col_num, value, header_format)

# Write data
for row_num, row in enumerate(df.values):
    for col_num, value in enumerate(row):
        ws_data.write(row_num + 1, col_num, value)

# Set column widths
ws_data.set_column('A:A', 12)  # Date
ws_data.set_column('B:B', 12)  # Day
ws_data.set_column('C:G', 10)  # Other columns
ws_data.set_column('J:J', 35)  # Book title

# ==================== SHEET 2: SUMMARY ====================
print("✅ Creating Summary sheet...")
ws_summary = wb.add_worksheet('Summary')
ws_summary.set_column('A:A', 30)
ws_summary.set_column('B:B', 50)

row = 0
ws_summary.merge_range(
    row, 0, row, 3, "ATOMIC HABITS TRACKER - SUMMARY", title_format)
row += 2

# Overall Stats
ws_summary.write(row, 0, "📊 OVERALL PERFORMANCE", subtitle_format)
row += 1

stats = [
    ("Tracking Period",
     f"{df['Date'].min().strftime('%B %d, %Y')} to {df['Date'].max().strftime('%B %d, %Y')}"),
    ("Total Days Tracked", len(df)),
    ("Average Completion Rate", f"{df['Completion_Rate'].mean():.1f}%"),
    ("Perfect Days (100%)", f"{(df['Completion_Rate'] == 100).sum()} days"),
    ("Best Day",
     f"{df.loc[df['Completion_Rate'].idxmax(), 'Date'].strftime('%B %d')} ({df['Completion_Rate'].max():.1f}%)"),
]

for label, value in stats:
    ws_summary.write(row, 0, label, label_format)
    ws_summary.write(row, 1, value)
    row += 1

row += 1

# Books
ws_summary.write(row, 0, "📚 READING & LEARNING", subtitle_format)
row += 1

books_stats = [
    ("Books Completed", df['Total_Books_Completed'].max()),
    ("Total Pages Read", f"{df['Pages_Read'].sum()} pages"),
    ("Reading Consistency", f"{(df['Reading_Done'].sum()/len(df))*100:.1f}%"),
    ("Total Learning Time", f"{df['Learning_Minutes'].sum()/60:.1f} hours"),
    ("Learning Consistency",
     f"{(df['Learning_Done'].sum()/len(df))*100:.1f}%"),
]

for label, value in books_stats:
    ws_summary.write(row, 0, label, label_format)
    ws_summary.write(row, 1, value)
    row += 1

row += 1

# Health
ws_summary.write(row, 0, "💪 HEALTH & FITNESS", subtitle_format)
row += 1

health_stats = [
    ("Workout Days", f"{df['Workout_Done'].sum()}/{len(df)} days"),
    ("Cardio Days", f"{df['Cardio_Done'].sum()}/{len(df)} days"),
    ("Average Steps", f"{df['Steps'].mean():.0f} steps/day"),
    ("Days with 8+ Water",
     f"{(df['Water_Glasses'] >= 8).sum()}/{len(df)} days"),
    ("Average Sleep", f"{df['Sleep_Hours'].mean():.1f} hours/night"),
]

for label, value in health_stats:
    ws_summary.write(row, 0, label, label_format)
    ws_summary.write(row, 1, value)
    row += 1

row += 1

# Finance
ws_summary.write(row, 0, "💰 FINANCE", subtitle_format)
row += 1

finance_stats = [
    ("Total Income", f"${df['Weekly_Income'].sum():.2f}"),
    ("Total Expenses", f"${df['Daily_Expense'].sum():.2f}"),
    ("Net Savings",
     f"${df['Weekly_Income'].sum() - df['Daily_Expense'].sum():.2f}"),
]

for label, value in finance_stats:
    ws_summary.write(row, 0, label, label_format)
    ws_summary.write(row, 1, value)
    row += 1

row += 1

# Relationships
ws_summary.write(row, 0, "❤️ RELATIONSHIPS", subtitle_format)
row += 1

rel_stats = [
    ("Family Check-ins", f"{df['Family_Checkin'].sum()}/{len(df)} days"),
    ("Friends Contacted", f"{df['Friend_Contact'].sum()} friends"),
]

for label, value in rel_stats:
    ws_summary.write(row, 0, label, label_format)
    ws_summary.write(row, 1, value)
    row += 1

# ==================== SHEET 3: CALENDAR HEATMAP ====================
print("✅ Creating Calendar Heatmap sheet...")
ws_calendar = wb.add_worksheet('Calendar Heatmap')

ws_calendar.merge_range(0, 0, 0, 7, "HABIT COMPLETION CALENDAR", title_format)

# Headers
days = ['Monday', 'Tuesday', 'Wednesday',
        'Thursday', 'Friday', 'Saturday', 'Sunday']
ws_calendar.write(2, 0, 'Week \\ Day', header_format)
for i, day in enumerate(days):
    ws_calendar.write(2, i+1, day[:3], header_format)

# Calendar data
df_cal = df.copy()
df_cal['Week'] = df_cal['Date'].dt.isocalendar().week
df_cal['DayOfWeek'] = df_cal['Date'].dt.dayofweek

weeks = sorted(df_cal['Week'].unique())
for i, week in enumerate(weeks):
    row = i + 3
    ws_calendar.write(row, 0, f"Week {week}", label_format)

    week_data = df_cal[df_cal['Week'] == week]
    for _, day_row in week_data.iterrows():
        col = day_row['DayOfWeek'] + 1
        rate = day_row['Completion_Rate']

        # Choose format based on rate
        if rate >= 90:
            cell_format = excellent_format
        elif rate >= 80:
            cell_format = good_format
        elif rate >= 70:
            cell_format = fair_format
        elif rate >= 60:
            cell_format = needs_work_format
        else:
            cell_format = poor_format

        ws_calendar.write(row, col, rate, cell_format)

# Legend
legend_row = len(weeks) + 5
ws_calendar.write(legend_row, 0, "Legend:", label_format)

legend_items = [
    ("90-100%: Excellent", excellent_format),
    ("80-89%: Good", good_format),
    ("70-79%: Fair", fair_format),
    ("60-69%: Needs Work", needs_work_format),
    ("<60%: Poor", poor_format),
]

for i, (text, fmt) in enumerate(legend_items):
    ws_calendar.write(legend_row + i + 1, 0, text, fmt)

ws_calendar.set_column('A:H', 12)

# ==================== SHEET 4: CHARTS DATA & DASHBOARD ====================
print("✅ Creating Charts Dashboard sheet...")
ws_charts = wb.add_worksheet('Dashboard')

# Title
ws_charts.merge_range('A1:P1', 'ATOMIC HABITS DASHBOARD', title_format)

# Prepare data for charts
# 1. Daily Completion Rate Data
ws_charts.write('A3', 'Day', header_format)
ws_charts.write('B3', 'Completion %', header_format)
for i, (idx, row) in enumerate(df.iterrows()):
    ws_charts.write(i+4, 0, i+1)
    ws_charts.write(i+4, 1, row['Completion_Rate'])

# Chart 1: Daily Completion Rate Line Chart
chart1 = wb.add_chart({'type': 'line'})
chart1.add_series({
    'name': 'Completion Rate',
    'categories': ['Dashboard', 4, 0, len(df)+3, 0],
    'values': ['Dashboard', 4, 1, len(df)+3, 1],
    'line': {'color': '#2E86AB', 'width': 2.5},
    'marker': {'type': 'circle', 'size': 5, 'fill': {'color': '#2E86AB'}},
})
chart1.set_title({'name': 'Daily Habit Completion Rate'})
chart1.set_x_axis({'name': 'Day'})
chart1.set_y_axis({'name': 'Completion Rate (%)', 'min': 0, 'max': 100})
chart1.set_size({'width': 720, 'height': 400})
ws_charts.insert_chart('D3', chart1)

# 2. Weekly Performance Data
ws_charts.write('A42', 'Week', header_format)
ws_charts.write('B42', 'Avg Completion %', header_format)
weekly_avg = df.groupby('Week')['Completion_Rate'].mean().reset_index()
for i, row in weekly_avg.iterrows():
    ws_charts.write(i+43, 0, row['Week'])
    ws_charts.write(i+43, 1, row['Completion_Rate'])

# Chart 2: Weekly Bar Chart
chart2 = wb.add_chart({'type': 'column'})
chart2.add_series({
    'name': 'Avg Completion',
    'categories': ['Dashboard', 43, 0, 43+len(weekly_avg)-1, 0],
    'values': ['Dashboard', 43, 1, 43+len(weekly_avg)-1, 1],
    'fill': {'color': '#06D6A0'},
})
chart2.set_title({'name': 'Average Completion by Week'})
chart2.set_x_axis({'name': 'Week'})
chart2.set_y_axis({'name': 'Completion Rate (%)', 'min': 0, 'max': 100})
chart2.set_size({'width': 480, 'height': 300})
ws_charts.insert_chart('D24', chart2)

# 3. Category Performance Data
ws_charts.write('E42', 'Category', header_format)
ws_charts.write('F42', 'Completion %', header_format)

categories_data = {
    'Learning': (df['Learning_Done'].sum() / len(df)) * 100,
    'Reading': (df['Reading_Done'].sum() / len(df)) * 100,
    'Workout': (df['Workout_Done'].sum() / len(df)) * 100,
    'Cardio': (df['Cardio_Done'].sum() / len(df)) * 100,
    'Steps 8K+': ((df['Steps'] >= 8000).sum() / len(df)) * 100,
    'Water 8+': ((df['Water_Glasses'] >= 8).sum() / len(df)) * 100,
    'Sleep 7+': ((df['Sleep_Hours'] >= 7).sum() / len(df)) * 100,
    'Family': (df['Family_Checkin'].sum() / len(df)) * 100
}

for i, (cat, val) in enumerate(categories_data.items()):
    ws_charts.write(i+43, 4, cat)
    ws_charts.write(i+43, 5, val)

# Chart 3: Category Bar Chart (Horizontal)
chart3 = wb.add_chart({'type': 'bar'})
chart3.add_series({
    'name': 'Completion %',
    'categories': ['Dashboard', 43, 4, 43+len(categories_data)-1, 4],
    'values': ['Dashboard', 43, 5, 43+len(categories_data)-1, 5],
    'fill': {'color': '#118AB2'},
})
chart3.set_title({'name': 'Habit Category Performance'})
chart3.set_x_axis({'name': 'Completion Rate (%)', 'min': 0, 'max': 100})
chart3.set_y_axis({'name': 'Category'})
chart3.set_size({'width': 480, 'height': 380})
ws_charts.insert_chart('L3', chart3)

# 4. Steps Data
ws_charts.write('H42', 'Day', header_format)
ws_charts.write('I42', 'Steps', header_format)
for i, (idx, row) in enumerate(df.iterrows()):
    ws_charts.write(i+43, 7, i+1)
    ws_charts.write(i+43, 8, row['Steps'])

# Chart 4: Steps Line Chart
chart4 = wb.add_chart({'type': 'line'})
chart4.add_series({
    'name': 'Daily Steps',
    'categories': ['Dashboard', 43, 7, 43+len(df)-1, 7],
    'values': ['Dashboard', 43, 8, 43+len(df)-1, 8],
    'line': {'color': '#FF6B6B', 'width': 2.5},
})
chart4.set_title({'name': 'Daily Steps Progress'})
chart4.set_x_axis({'name': 'Day'})
chart4.set_y_axis({'name': 'Steps'})
chart4.set_size({'width': 480, 'height': 300})
ws_charts.insert_chart('L24', chart4)

# 5. Learning Types Pie Chart Data
ws_charts.write('K42', 'Learning Type', header_format)
ws_charts.write('L42', 'Count', header_format)

learning_df = df[df['Learning_Done'] == True]
learning_types = learning_df['Learning_Type'].value_counts()

for i, (ltype, count) in enumerate(learning_types.items()):
    ws_charts.write(i+43, 10, str(ltype))
    ws_charts.write(i+43, 11, count)

# Chart 5: Learning Types Pie Chart
chart5 = wb.add_chart({'type': 'pie'})
chart5.add_series({
    'name': 'Learning Types',
    'categories': ['Dashboard', 43, 10, 43+len(learning_types)-1, 10],
    'values': ['Dashboard', 43, 11, 43+len(learning_types)-1, 11],
})
chart5.set_title({'name': 'Learning Activity Breakdown'})
chart5.set_size({'width': 480, 'height': 300})
ws_charts.insert_chart('L44', chart5)

# Set column widths
ws_charts.set_column('A:A', 10)
ws_charts.set_column('B:B', 15)

print("\n✅ Closing workbook...")
wb.close()

print("=" * 70)
print("✅ SUCCESS! Excel Dashboard Created with xlsxwriter")
print("=" * 70)
print("\nFile saved as: Atomic_Habits_Dashboard_v2.xlsx")
print("\nThe workbook contains:")
print("  📊 Data - Raw habit tracking data")
print("  📈 Summary - Key statistics and insights")
print("  🗓️ Calendar Heatmap - Color-coded visual calendar")
print("  📉 Dashboard - 5 interactive charts with data tables")
print("\nCharts included:")
print("  1. Daily Completion Rate (Line Chart)")
print("  2. Weekly Performance (Bar Chart)")
print("  3. Category Performance (Horizontal Bar Chart)")
print("  4. Daily Steps Progress (Line Chart)")
print("  5. Learning Activity Breakdown (Pie Chart)")
print("\n✅ Charts should now display properly in Excel!")
print("=" * 70)
