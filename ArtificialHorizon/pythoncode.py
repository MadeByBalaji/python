import tkinter as tk
import math

class AttitudeIndicator(tk.Canvas):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(bg="black", bd=0, highlightthickness=0)
        self.width = self.winfo_reqwidth()
        self.height = self.winfo_reqheight()
        self.center_x = self.width / 2
        self.center_y = self.height / 2
        self.pitch = 0
        self.roll = 0
        self.yaw = 0
        self.draw_horizon()

    def draw_horizon(self):
        self.delete("horizon")
        horizon_length = min(self.width, self.height) * 0.4
        horizon_thickness = 5
        horizon_color = "white"
        horizon_angle = math.radians(self.roll)
        horizon_x1 = self.center_x - horizon_length * math.cos(horizon_angle)
        horizon_y1 = self.center_y + horizon_length * math.sin(horizon_angle)
        horizon_x2 = self.center_x + horizon_length * math.cos(horizon_angle)
        horizon_y2 = self.center_y - horizon_length * math.sin(horizon_angle)
        self.create_line(horizon_x1, horizon_y1, horizon_x2, horizon_y2,
                         fill=horizon_color, width=horizon_thickness, tags="horizon")

    def update_attitude(self, pitch, roll, yaw):
        self.pitch = pitch
        self.roll = roll
        self.yaw = yaw
        self.draw_horizon()

def update_attitude_indicator():
    try:
        pitch = float(pitch_entry.get())
        roll = float(roll_entry.get())
        yaw = float(yaw_entry.get())
        attitude_indicator.update_attitude(pitch, roll, yaw)
    except ValueError:
        pass
    root.after(100, update_attitude_indicator)

root = tk.Tk()
root.title("Attitude Indicator")

attitude_indicator = AttitudeIndicator(root, width=400, height=400)
attitude_indicator.pack()

tk.Label(root, text="Pitch (X axis):").pack()
pitch_entry = tk.Entry(root)
pitch_entry.pack()

tk.Label(root, text="Roll (Y axis):").pack()
roll_entry = tk.Entry(root)
roll_entry.pack()

tk.Label(root, text="Yaw (Z axis):").pack()
yaw_entry = tk.Entry(root)
yaw_entry.pack()

update_attitude_indicator()

root.mainloop()
