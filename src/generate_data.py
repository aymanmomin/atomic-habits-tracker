import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Date range: Jan 1 - Feb 3, 2026
start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 2, 3)
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

# Initialize data structure
data = []

# Book titles for personal development reading
books = [
    "Atomic Habits - James Clear",
    "The Psychology of Money - Morgan Housel",
    "Deep Work - Cal Newport",
    "Thinking, Fast and Slow - Daniel Kahneman",
    "How to Win Friends - Dale Carnegie"
]
current_book = 0
pages_read_in_book = 0
books_completed = []

# Friend names for relationship tracking
friends = ["Sarah", "Mike", "Priya", "Alex",
           "Jordan", "Emma", "Chris", "Fatima"]
last_friend_contact = 0

for i, date in enumerate(date_range):
    day_of_week = date.strftime('%A')
    is_weekend = day_of_week in ['Saturday', 'Sunday']
    week_num = date.isocalendar()[1]

    # Career - Daily Learning (more consistent as weeks progress)
    learning_probability = 0.7 + (i * 0.005)  # Increases over time
    learning_done = random.random() < learning_probability
    if learning_done:
        learning_minutes = random.randint(45, 150)
        learning_type = random.choice(
            ['Reading', 'Course', 'Video', 'Project', 'Reading+Course', 'Video+Project'])
    else:
        learning_minutes = 0
        learning_type = 'None'

    # Personal Development - Reading (aiming for ~50 pages/day to finish 1 book/week)
    reading_probability = 0.75 + (i * 0.003)
    reading_done = random.random() < reading_probability
    if reading_done:
        pages_today = random.randint(30, 80)
        pages_read_in_book += pages_today
    else:
        pages_today = 0

    # Check if book finished (assuming ~350 pages per book)
    book_finished_today = False
    if pages_read_in_book >= 350:
        books_completed.append(books[current_book % len(books)])
        book_finished_today = True
        current_book += 1
        pages_read_in_book = 0

    current_book_name = books[current_book % len(books)]

    # Finance - Weekly income and daily expenses
    # Works 24 hours/week at $14.04/hour = $337.00/week
    weekly_income = 337.00 if day_of_week == 'Sunday' else 0

    # Daily expenses with much more variation - some days high spending, some minimal
    expense_type = random.random()
    if expense_type < 0.2:  # 20% chance of high spending day
        # Big expense (eating out, shopping, entertainment)
        daily_expense = random.uniform(60, 120)
    elif expense_type < 0.5:  # 30% chance of very low spending
        # Minimal spending (stayed home, packed lunch)
        daily_expense = random.uniform(5, 15)
    else:  # 50% normal spending
        if is_weekend:
            daily_expense = random.uniform(25, 45)  # Moderate weekend spending
        else:
            daily_expense = random.uniform(15, 30)  # Regular weekday expenses

    # Health/Fitness - Workout (better on weekdays)
    workout_probability = 0.8 if not is_weekend else 0.6
    workout_done = random.random() < workout_probability
    workout_minutes = random.randint(30, 60) if workout_done else 0

    # Cardio
    cardio_probability = 0.7
    cardio_done = random.random() < cardio_probability
    cardio_minutes = random.randint(15, 30) if cardio_done else 0

    # Steps - with realistic very low days, especially on weekends (rest/lazy days)
    if is_weekend:
        if random.random() < 0.4:  # 40% chance of very low steps on weekend (lazy/rest day)
            steps = random.randint(500, 1800)
        elif workout_done or cardio_done:
            steps = random.randint(8000, 15000)
        else:
            steps = random.randint(3000, 7000)
    else:  # Weekday
        if random.random() < 0.15:  # 15% chance of low steps (sick, busy, tired)
            steps = random.randint(800, 2500)
        elif workout_done or cardio_done:
            steps = random.randint(8000, 15000)
        else:
            steps = random.randint(3000, 7000)

    # Water intake (glasses, aiming for 8)
    water_probability = 0.75
    if random.random() < water_probability:
        water_glasses = random.randint(6, 10)
    else:
        water_glasses = random.randint(3, 6)

    # Sleep (7-8 hours between 11pm-12:30am to 7am)
    sleep_hours = round(random.uniform(6.5, 8.5), 1)
    sleep_time = random.choice(
        ['11:00 PM', '11:30 PM', '12:00 AM', '12:30 AM'])
    wake_time = '7:00 AM'

    # Relationships - Family check-in (very consistent)
    family_checkin = random.random() < 0.95  # Very high compliance

    # Friend contact (1 per week)
    friend_contact_done = False
    friend_name = ''
    if i % 7 == 0 and i > 0:  # Once a week
        friend_contact_done = random.random() < 0.85
        if friend_contact_done:
            friend_name = friends[last_friend_contact % len(friends)]
            last_friend_contact += 1

    # Calculate daily completion rate
    habits_completed = sum([
        learning_done,
        reading_done,
        workout_done,
        cardio_done,
        steps >= 8000,
        water_glasses >= 8,
        sleep_hours >= 7,
        family_checkin,
        # Only counts on designated days
        (friend_contact_done if i % 7 == 0 else True)
    ])

    total_habits = 9
    completion_rate = (habits_completed / total_habits) * 100

    # Append day's data
    data.append({
        'Date': date.strftime('%Y-%m-%d'),
        'Day': day_of_week,
        'Week': week_num,
        'IsWeekend': is_weekend,

        # Career
        'Learning_Done': learning_done,
        'Learning_Minutes': learning_minutes,
        'Learning_Type': learning_type,

        # Personal Development
        'Reading_Done': reading_done,
        'Pages_Read': pages_today,
        'Current_Book': current_book_name,
        'Book_Finished': book_finished_today,
        'Total_Books_Completed': len(books_completed),

        # Finance
        'Weekly_Income': weekly_income,
        'Daily_Expense': round(daily_expense, 2),

        # Health/Fitness
        'Workout_Done': workout_done,
        'Workout_Minutes': workout_minutes,
        'Cardio_Done': cardio_done,
        'Cardio_Minutes': cardio_minutes,
        'Steps': steps,
        'Water_Glasses': water_glasses,
        'Sleep_Hours': sleep_hours,
        'Sleep_Time': sleep_time,
        'Wake_Time': wake_time,

        # Relationships
        'Family_Checkin': family_checkin,
        'Friend_Contact': friend_contact_done,
        'Friend_Name': friend_name,

        # Overall
        'Habits_Completed': habits_completed,
        'Total_Habits': total_habits,
        'Completion_Rate': round(completion_rate, 1)
    })

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('../data/habits_data.csv', index=False)

print(
    f"✅ Generated {len(df)} days of habit tracking data (Jan 1 - Feb 3, 2026)")
print(f"\n📚 Books completed: {len(books_completed)}")
if books_completed:
    for book in books_completed:
        print(f"   - {book}")
print(f"\n📊 Overall Statistics:")
print(f"   Average completion rate: {df['Completion_Rate'].mean():.1f}%")
print(
    f"   Best day: {df.loc[df['Completion_Rate'].idxmax(), 'Date']} ({df['Completion_Rate'].max():.1f}%)")
print(
    f"   Total learning time: {df['Learning_Minutes'].sum()} minutes ({df['Learning_Minutes'].sum()/60:.1f} hours)")
print(f"   Total pages read: {df['Pages_Read'].sum()} pages")
print(f"   Average steps: {df['Steps'].mean():.0f} steps/day")
print(
    f"   Days with 8+ glasses of water: {(df['Water_Glasses'] >= 8).sum()} days")
print("\nData saved to: data/habits_data.csv")
