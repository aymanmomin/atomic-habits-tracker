# Data Dictionary

## Dataset: habits_data.csv

**Format**: CSV (Comma-Separated Values)  
**Rows**: 34 (January 1 - February 3, 2026)  
**Columns**: 29

---

## Column Definitions

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Date` | Date | 2026-01-01 to 2026-02-03 | Date of tracking in YYYY-MM-DD format |
| `Day` | String | Monday-Sunday | Day of the week |
| `Week` | Integer | 1-6 | ISO week number |
| `IsWeekend` | Boolean | True/False | Whether the day is Saturday or Sunday |

### Career & Learning

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Learning_Done` | Boolean | True/False | Whether any learning activity was completed |
| `Learning_Minutes` | Integer | 0-150 | Minutes spent on learning activities |
| `Learning_Type` | String | Reading, Course, Video, Project, (combinations), None | Type of learning activity |

### Personal Development (Reading)

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Reading_Done` | Boolean | True/False | Whether reading was completed |
| `Pages_Read` | Integer | 0-80 | Number of pages read |
| `Current_Book` | String | Book title | Title of book currently being read |
| `Book_Finished` | Boolean | True/False | Whether a book was completed on this day |
| `Total_Books_Completed` | Integer | 0+ | Cumulative count of books finished |

### Finance

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Weekly_Income` | Float | 0 or 337.0 | Weekly income ($337 on payment days, $0 otherwise) |
| `Daily_Expense` | Float | 5.00-120.00 | Daily expenses in dollars |

### Health & Fitness

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Workout_Done` | Boolean | True/False | Whether a workout was completed |
| `Workout_Minutes` | Integer | 0-60 | Minutes spent exercising |
| `Cardio_Done` | Boolean | True/False | Whether cardio exercise was completed |
| `Cardio_Minutes` | Integer | 0-30 | Minutes spent on cardio |
| `Steps` | Integer | 500-15000 | Daily step count |
| `Water_Glasses` | Integer | 3-10 | Number of glasses of water consumed |
| `Sleep_Hours` | Float | 6.5-8.5 | Hours of sleep (goal: 7+) |
| `Sleep_Time` | String | Various | Time went to bed |
| `Wake_Time` | String | 7:00 AM | Wake up time (consistent) |

### Relationships

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Family_Checkin` | Boolean | True/False | Whether family check-in was completed |
| `Friend_Contact` | Boolean | True/False | Whether a friend was contacted |
| `Friend_Name` | String | Name or empty | Name of friend contacted (if applicable) |

### Overall Metrics

| Column Name | Data Type | Range/Values | Description |
|------------|-----------|--------------|-------------|
| `Habits_Completed` | Integer | 0-9 | Number of daily habits successfully completed |
| `Total_Habits` | Integer | 9 | Total number of habits tracked |
| `Completion_Rate` | Float | 0-100 | Percentage of habits completed (Habits_Completed / Total_Habits × 100) |

---

## Habit Completion Criteria

A habit is considered "completed" based on the following rules:

1. **Learning**: `Learning_Done = True`
2. **Reading**: `Reading_Done = True`
3. **Workout**: `Workout_Done = True`
4. **Cardio**: `Cardio_Done = True`
5. **Steps**: `Steps >= 8000`
6. **Water**: `Water_Glasses >= 8`
7. **Sleep**: `Sleep_Hours >= 7`
8. **Family**: `Family_Checkin = True`
9. **Friends**: `Friend_Contact = True` (only on designated contact days)

---

## Data Generation Notes

- Data is synthetically generated using `generate_data.py`
- Patterns include:
  - Weekend vs. weekday variations
  - Correlated behaviors (e.g., workout days → higher steps)
  - Increasing learning consistency over time
  - Realistic book reading progression (4 books completed)
  - Part-time income pattern ($337 weekly)
  - Variable daily expenses with occasional high-spending days

---

## Usage Examples

### Calculate Average Completion Rate
```python
import pandas as pd
df = pd.read_csv('habits_data.csv')
avg_completion = df['Completion_Rate'].mean()
print(f"Average: {avg_completion:.1f}%")
```

### Find Best Performing Days
```python
best_days = df[df['Completion_Rate'] >= 90]
print(f"Days with 90%+ completion: {len(best_days)}")
```

### Weekend vs Weekday Analysis
```python
weekend = df[df['IsWeekend'] == True]['Completion_Rate'].mean()
weekday = df[df['IsWeekend'] == False]['Completion_Rate'].mean()
print(f"Weekend: {weekend:.1f}% | Weekday: {weekday:.1f}%")
```
