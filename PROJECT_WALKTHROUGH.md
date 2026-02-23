# Project Walkthrough

**Thanks for checking out this project!** If you're an interviewer or just curious about the work, this guide explains the thinking behind it, the technical approach, and what I learned building it.

Feel free to jump to any section that interests you.

## The 2-Minute Overview

"I built this project because I was reading Atomic Habits and wanted to actually track whether I was improving my habits or just feeling like I was. I track 9 different habits across my life - things like daily learning, reading, workouts, sleep, and staying in touch with family and friends.

The interesting part was building the automation. Instead of manually creating charts every week, I wrote Python scripts that generate an Excel dashboard automatically. The data generation script creates realistic habit data with patterns like weekend vs weekday differences, and then the dashboard script uses xlsxwriter to create a full Excel workbook with charts, a calendar heatmap, and summary statistics.

What I learned from the data was actually pretty eye-opening. My completion rate drops about 15% on weekends, and there's a strong correlation between days I do learning and days I read. The calendar heatmap makes it really obvious when I'm building momentum versus when I'm slipping."

## Common Interview Questions

### "Walk me through how you built this"

Start with the problem: I wanted to track habits but didn't want manual data entry to become another habit I'd fail at.

Technical approach:
- Used Pandas to structure the data (34 days, 29 variables)
- Created realistic patterns - like higher steps on workout days, lower completion on weekends
- Built the Excel dashboard using xlsxwriter instead of openpyxl because I needed more control over chart formatting
- Added conditional formatting for the calendar heatmap (color coding based on completion percentage)

The hardest part was making the synthetic data look realistic. I had to think about correlations - like if someone works out, they probably get more steps that day. Or weekend spending tends to be higher.

### "What insights did you find?"

Three main things:
1. Weekend performance is consistently worse (about 15% lower completion)
2. Learning and reading habits are correlated - days I do one, I usually do the other
3. Even though I'm saving money overall ($368 after 34 days), I spent more than my daily income 85% of the time. That was surprising.

The calendar heatmap was the most useful visualization because I could see patterns over time, like building a streak and then breaking it.

### "What would you do differently or add next?"

If I had more time:
- Build a Streamlit web app for real-time data entry instead of Excel
- Add predictions using time series forecasting - like predicting which habits I'm most likely to skip
- Implement statistical tests to confirm the weekend effect is significant
- Connect it to a database instead of CSV files

I'd also want to track more granular data, like what time of day I'm most productive for learning activities.

### "Why Python and Excel instead of just Python visualizations?"

Two reasons: First, Excel is what most businesses actually use. Showing I can automate Excel workflows is practical. Second, stakeholders can interact with the Excel file without running Python code. It's more accessible.

I did consider using matplotlib or Tableau, but xlsxwriter let me create something non-technical users could explore on their own.

### "How does this relate to data analysis work?"

The workflow is identical:
- Define metrics (what habits to track, how to measure success)
- Collect/generate data
- Clean and structure it (Pandas)
- Create visualizations (Excel dashboard)
- Extract insights (the weekend pattern, correlations)
- Communicate findings

In a business context, this same pipeline applies to customer behavior analysis, product usage tracking, or marketing campaign performance.

## Technical Deep Dive Questions

### "How did you generate realistic data?"

I used probability distributions with temporal patterns:
```python
# Learning increases over time
learning_probability = 0.7 + (day_number * 0.005)

# Steps vary by activity and day type
if weekend and rest_day:
    steps = random.randint(500, 1800)
elif workout_done:
    steps = random.randint(8000, 15000)
```

I also built in correlations - workout days lead to higher steps, weekends have different spending patterns, books get finished at realistic paces (not every day).

### "Why xlsxwriter instead of openpyxl?"

xlsxwriter is write-only but much faster and has better chart formatting control. Since I'm generating the file from scratch (not editing existing), write-only is fine. It also has cleaner syntax for complex formatting.

openpyxl is better when you need to read and modify existing files.

### "What's the data structure?"

A flat CSV with 29 columns:
- Date/time info (date, day of week, weekend flag)
- Boolean completion flags (did I do the habit?)
- Numeric metrics (pages read, workout minutes, steps)
- Categorical data (book titles, learning types)
- Calculated metrics (completion rate, cumulative books)

Each row is one day. It's denormalized on purpose - easier to analyze and visualize.

### "How did you handle the calendar heatmap?"

It's a grid where rows are weeks and columns are days of the week. I used conditional formatting with color scales:
- 90-100%: Dark green
- 80-89%: Light green  
- 70-79%: Yellow
- 60-69%: Orange
- Below 60%: Red

The tricky part was mapping dates to the correct week/day grid position.

## If They Ask to See Code

Point to specific sections:

**Data generation**: `generate_data.py` lines 30-120 show how I created realistic patterns

**Dashboard creation**: `create_excel_dashboard_v2.py` lines 80-150 show the chart creation logic

**Calendar heatmap**: Lines 180-220 in the dashboard script

**Color formatting**: Lines 50-70 define all the conditional formatting rules

## Handling "Why This Project?"

Keep it personal but professional:

"I'm interested in how data can drive personal improvement. After reading Atomic Habits, I wanted to see if the book's ideas actually worked in practice. Could I measure habit formation? What patterns would emerge?

Building this project taught me that tracking itself makes you more accountable. Just knowing I'd see the data made me more consistent. That's a powerful insight - measurement changes behavior.

From a technical standpoint, I wanted experience with the full analytics pipeline, not just Kaggle notebooks. This project has data generation, ETL, visualization, and insight extraction."

## Connecting to the Role

Data Analyst: "This shows I can build automated reporting, create dashboards stakeholders can use, and find actionable insights from behavioral data."

Data Scientist: "This demonstrates data pipeline design, statistical analysis of patterns, and the scientific method - hypothesis (habits compound over time), measurement (tracking), and analysis (finding patterns)."

Business Intelligence: "The Excel automation is directly applicable. In BI roles, you often need to generate reports programmatically. This shows I can do that."

## Quick Stats to Remember

- 34 days of tracking
- 29 variables monitored
- 9 core habits tracked
- 76% average completion rate
- 4 books completed
- 53+ hours of learning
- $368 net savings

## What Makes This Different

"Most student projects use existing datasets from Kaggle. I generated my own data with realistic patterns, which required thinking through correlations and temporal effects. That's closer to real data engineering work.

Also, the Excel automation piece is unique. Most data science students focus on Python visualizations, but showing I can create tools that non-technical users can interact with is practical."

## Weaknesses (If Asked)

Be honest:
- "The data is synthetic, not real tracking. In a real version, I'd need a data input interface."
- "No statistical testing yet - I can see patterns but haven't validated significance."
- "The 34-day timeframe is short. Longer tracking would show better trends."
- "No predictive component - it's descriptive analytics, not prescriptive."

Then pivot: "Those are all things I'd add in version 2.0. The foundation is solid."

## Reading the Repo Structure

If they're looking at GitHub:

- `README.md` - Start here for overview
- `generate_data.py` - See how data is created
- `create_excel_dashboard_v2.py` - Main dashboard script
- `DATA_DICTIONARY.md` - All variable definitions
- `habits_data.csv` - Sample dataset output
- Run the scripts to see the Excel dashboard

## Final Tips

- Keep explanations concise but specific
- Use actual numbers from the project
- Connect everything back to the role you're applying for
- Be ready to show code if they want details
- Acknowledge limitations but emphasize what you learned

The key is showing you can complete a full project, not just follow tutorials.
