
import tkinter as tk

GRID_SIZE = 5        # You can expand this to any size
CELL_SIZE = 60       # Pixel size of each grid cell

class RobotSimulatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Robot Grid Simulator")

        # Initial robot state
        self.robot_x = 0
        self.robot_y = 0
        self.direction = "NORTH"
        self.battery = 100

        # Obstacles list
        self.obstacles = [(2, 2), (3, 1)]  # Example obstacles

        # Canvas for grid
        self.canvas = tk.Canvas(root, width=GRID_SIZE * CELL_SIZE, height=GRID_SIZE * CELL_SIZE)
        self.canvas.grid(row=0, column=0, rowspan=10)

        # Control buttons
        self.forward_btn = tk.Button(root, text="Forward", command=self.move_forward)
        self.left_btn = tk.Button(root, text="Left", command=self.turn_left)
        self.right_btn = tk.Button(root, text="Right", command=self.turn_right)
        self.report_btn = tk.Button(root, text="Report", command=self.report)
        self.ne_btn = tk.Button(root, text="NE", command=self.move_ne)
        self.sw_btn = tk.Button(root, text="SW", command=self.move_sw)

        self.forward_btn.grid(row=0, column=1, padx=10, pady=2)
        self.left_btn.grid(row=1, column=1, padx=10, pady=2)
        self.right_btn.grid(row=2, column=1, padx=10, pady=2)
        self.report_btn.grid(row=3, column=1, padx=10, pady=2)
        self.ne_btn.grid(row=4, column=1, padx=10, pady=2)
        self.sw_btn.grid(row=5, column=1, padx=10, pady=2)

        # Labels
        self.status_label = tk.Label(root, text="")
        self.battery_label = tk.Label(root, text="")
        self.status_label.grid(row=6, column=1, padx=10, pady=5)
        self.battery_label.grid(row=7, column=1, padx=10, pady=5)

        self.draw_grid()
        self.draw_robot()
        self.update_labels()

    def draw_grid(self):
        self.canvas.delete("all")
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                x1 = j * CELL_SIZE
                y1 = i * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                self.canvas.create_rectangle(x1, y1, x2, y2, outline="gray")

        # Draw obstacles
        for x, y in self.obstacles:
            ox1 = x * CELL_SIZE
            oy1 = (GRID_SIZE - 1 - y) * CELL_SIZE
            ox2 = ox1 + CELL_SIZE
            oy2 = oy1 + CELL_SIZE
            self.canvas.create_rectangle(ox1, oy1, ox2, oy2, fill="gray")

    def draw_robot(self):
        self.canvas.delete("robot")
        x = self.robot_x * CELL_SIZE + CELL_SIZE / 2
        y = (GRID_SIZE - 1 - self.robot_y) * CELL_SIZE + CELL_SIZE / 2
        size = 20

        if self.direction == "NORTH":
            points = [x, y - size, x - size, y + size, x + size, y + size]
        elif self.direction == "EAST":
            points = [x + size, y, x - size, y - size, x - size, y + size]
        elif self.direction == "SOUTH":
            points = [x, y + size, x - size, y - size, x + size, y - size]
        elif self.direction == "WEST":
            points = [x - size, y, x + size, y - size, x + size, y + size]

        self.canvas.create_polygon(points, fill="blue", tag="robot")

    def update_labels(self):
        self.status_label.config(text=f"Position: ({self.robot_x}, {self.robot_y}), Facing: {self.direction}")
        self.battery_label.config(text=f"Battery: {self.battery}%")

    def is_valid_position(self, x, y):
        return (0 <= x < GRID_SIZE) and (0 <= y < GRID_SIZE) and ((x, y) not in self.obstacles)

    def consume_battery(self):
        if self.battery <= 0:
            self.status_label.config(text="Battery depleted.")
            return False
        self.battery -= 1
        return True

    def move_forward(self):
        if not self.consume_battery():
            return

        dx, dy = 0, 0
        if self.direction == "NORTH":
            dy = 1
        elif self.direction == "EAST":
            dx = 1
        elif self.direction == "SOUTH":
            dy = -1
        elif self.direction == "WEST":
            dx = -1

        new_x = self.robot_x + dx
        new_y = self.robot_y + dy

        if self.is_valid_position(new_x, new_y):
            self.robot_x = new_x
            self.robot_y = new_y

        self.refresh()

    def move_ne(self):
        if not self.consume_battery():
            return
        new_x = self.robot_x + 1
        new_y = self.robot_y + 1
        if self.is_valid_position(new_x, new_y):
            self.robot_x = new_x
            self.robot_y = new_y
        self.refresh()

    def move_sw(self):
        if not self.consume_battery():
            return
        new_x = self.robot_x - 1
        new_y = self.robot_y - 1
        if self.is_valid_position(new_x, new_y):
            self.robot_x = new_x
            self.robot_y = new_y
        self.refresh()

    def turn_left(self):
        directions = ["NORTH", "WEST", "SOUTH", "EAST"]
        idx = directions.index(self.direction)
        self.direction = directions[(idx + 1) % 4]
        self.refresh()

    def turn_right(self):
        directions = ["NORTH", "EAST", "SOUTH", "WEST"]
        idx = directions.index(self.direction)
        self.direction = directions[(idx + 1) % 4]
        self.refresh()

    def report(self):
        print(f"Position: ({self.robot_x}, {self.robot_y}), Facing: {self.direction}")
        self.update_labels()

    def refresh(self):
        self.draw_grid()
        self.draw_robot()
        self.update_labels()

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = RobotSimulatorGUI(root)
    root.mainloop()
    print(tk.TkVersion)
