# Weekly Study Time Tracker

## Project Description
Weekly Study Time Tracker is a Python-based application that helps users record, manage, and analyze their daily study sessions.

## Features
- Add new study sessions.
- Save study records in a CSV file.
- View all saved study sessions.
- Calculate total and average study hours.
- Analyze subject-wise study time.
- Display subject-wise bar charts.
- Display daily study time line charts.

## Technologies Used
- Python
- CSV
- Pandas
- Matplotlib

## Project Structure
```text
weekly-study-tracker/
│
├── study_tracker.py
├── study_log.csv
└── README.md
```

## How to Run
1. Install Python.
2. Install required libraries:
   ```bash
   python -m pip install pandas matplotlib
   ```
3. Run the program:
   ```bash
   python study_tracker.py
   ```

## Menu Options
1. Add Study Session
2. View Saved Sessions
3. Show Study Summary
4. Display Charts
5. Exit

## Author
Daksh Arora

## Study Charts

### Subject-wise Study Hours
![Subject Bar Chart](subjectbarchart.png)

### Daily Study Hours
![Daily Line Chart](dailylinechart.png)
