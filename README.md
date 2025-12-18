# Python Generators – Advanced Data Processing

## Project Overview
This project demonstrates advanced usage of Python generators to efficiently handle large datasets, stream SQL data, process records in batches, lazily load paginated results, and compute aggregate values using minimal memory.

The project integrates Python with MySQL and applies generator-based solutions to simulate real-world data streaming scenarios.

---

## Learning Objectives
- Master Python generators using `yield`
- Stream SQL data row by row
- Process large datasets in batches
- Implement lazy pagination
- Perform memory-efficient aggregation
- Integrate Python with MySQL databases

---

## Technologies Used
- Python 3.x
- MySQL
- SQL
- Git & GitHub

---

## Tasks Breakdown

### Task 0: Database Setup
- Created MySQL database `ALX_prodev`
- Created `user_data` table
- Seeded data from CSV file

### Task 1: Stream Users Generator
- Generator streams SQL rows one by one

### Task 2: Batch Processing
- Fetch users in batches
- Filter users above age 25

### Task 3: Lazy Pagination
- Generator loads paginated results on demand

### Task 4: Memory-Efficient Aggregation
- Generator streams user ages
- Average calculated without loading entire dataset

---

## How to Run
```bash
python3 0-main.py
python3 1-main.py
python3 2-main.py
python3 3-main.py
python3 4-stream_ages.py
