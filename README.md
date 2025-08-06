# Robot Grid Simulator

## Project Title and Purpose
The **Robot Grid Simulator** is a Python-based simulation tool that demonstrates how a simple robot can navigate within a grid. The robot can move forward, rotate, move diagonally, avoid obstacles, and track its battery level. This project acts as a foundation for future integration with ROS2, where real robot topics, services, and actions can be implemented.

---

## How to Run
**Requirements:**
- Python 3.x
- Tkinter (built into most Python installations)

**Run the simulator:**
```bash
python3 task_3.py
```

## Brief Description of Each Feature or Method

### Features

- **Grid Display**  
  Displays a 5x5 grid using the Tkinter Canvas widget, allowing users to visualize the robot's movement in real time.

- **Robot Movement**  
  Supports directional commands such as Forward, Left, Right, as well as diagonal movements like NE (North-East) and SW (South-West).

- **Directional Indicator**  
  The robot is represented as a triangle that rotates to indicate its current orientation (NORTH, EAST, SOUTH, WEST).

- **Obstacle Avoidance**  
  Specific grid cells are designated as obstacles. The robot will not move into these cells and respects boundary limits.

- **Battery Simulation**  
  The robot starts with a full battery (100%). Each movement command reduces the battery by 5%. When the battery reaches 0%, movement is disabled until recharged (if added).

- **Status Reporting**  
  Displays the current `(x, y)` position and facing direction in both the GUI interface and the console using the "Report" button.

- **Expandable Grid**  
  You can easily modify the `GRID_SIZE` variable in the code to expand the grid beyond 5x5 if needed.

---

###  Key Methods

- **`draw_grid()`**  
  Renders the grid lines and obstacles on the canvas.

- **`draw_robot()`**  
  Draws the robot triangle at its current `(x, y)` location, facing the appropriate direction.

- **`move_forward()`**  
  Moves the robot one step forward based on its current orientation if the path is not blocked.

- **`move_ne()` / `move_sw()`**  
  Handles diagonal movement by updating both `x` and `y` coordinates simultaneously.

- **`turn_left()` / `turn_right()`**  
  Rotates the robot’s direction 90 degrees counterclockwise or clockwise.

- **`report()`**  
  Prints and displays the robot's current position and direction.

- **`is_valid_position(x, y)`**  
  Checks whether a cell is within bounds and not occupied by an obstacle.

- **`consume_battery()`**  
  Deducts 5% battery per movement. Blocks movement when battery is depleted.

- **`update_labels()`**  
  Refreshes the GUI labels for position and battery status.

- **`refresh()`**  
  Redraws the entire grid and robot to reflect the current state.
