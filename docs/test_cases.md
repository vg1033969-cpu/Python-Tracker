# Productivity Tracker – Test Cases

## 1. Objective

To verify that the Productivity Tracker correctly manages tasks, validates inputs and handles operations involving nonexistent tasks.

## 2. Test Cases

| Test ID | Test Description | Expected Result |
|---|---|---|
| TC01 | Add a valid task | Task is created |
| TC02 | View saved tasks | Tasks are displayed |
| TC03 | Search for an existing task | Correct task is returned |
| TC04 | Update task priority | Priority is updated |
| TC05 | Mark a task completed | Status becomes Completed |
| TC06 | Delete an existing task | Task is deleted |
| TC07 | Add an empty task name | ValueError is raised |
| TC08 | Enter an invalid category | ValueError is raised |
| TC09 | Enter an invalid priority | ValueError is raised |
| TC10 | Enter an invalid deadline | ValueError is raised |
| TC11 | Enter an invalid status | ValueError is raised |
| TC12 | Search for a nonexistent task | None is returned |
| TC13 | Update a nonexistent task | False is returned |
| TC14 | Delete a nonexistent task | False is returned |

## 3. Testing Method

Automated testing was performed using the Pytest framework.

Command:

`python -m pytest -v`

## 4. Result

All 14 automated test cases passed successfully during testing.

Manual testing was also performed on the Tkinter graphical interface to verify task creation, updating, deletion, completion and productivity analytics.