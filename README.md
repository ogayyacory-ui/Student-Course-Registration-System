# Student Course Registration System

A terminal-based Python application for managing students, courses, and course registrations at a small training school.

## Features

- Add and view students
- Search students by ID or name
- Add and view courses
- Register students to courses
- Prevent duplicate students and duplicate courses
- Prevent duplicate course registrations
- Enforce course capacity limits
- View students enrolled in a course
- View courses registered by a student
- Delete students and courses
- Update student and course details
- Show available slots in a course
- Export a registration report to `reports/registration_report.txt`
- Save and load data from JSON files
- Track registration date and time
- Sort students alphabetically
- Sort courses by available slots

## File Structure

- `main.py` — application entry point and user menu
- `model/person.py` — base `Person` class
- `model/student.py` — `Student` class inherits from `Person`
- `model/course.py` — `Course` class
- `services/school_system.py` — `SchoolSystem` logic and file persistence
- `data/students.json` — saved student records
- `data/courses.json` — saved course records
- `data/registrations.json` — saved registration records
- `reports/registration_report.txt` — exported registration report

## How to Run

1. Open a terminal in the project directory.
2. Run:

```bash
python3 main.py
```

3. Follow the menu prompts to manage students, courses, and registrations.

## Data Files

The application uses JSON files in the `data/` folder:

- `students.json`
- `courses.json`
- `registrations.json`

Sample data is already provided in these files.

## Classes Used

- `Person`
- `Student`
- `Course`
- `SchoolSystem`

## Challenges Faced

- Implementing persistent file storage with JSON
- Validating input safely without crashing
- Handling duplicate records and course capacity limits
- Adding useful bonus features like update/delete commands and report export

## Notes

- The application automatically loads saved data on start.
- Data is saved when you choose option `0` to exit, and can also be saved manually.

