import tkinter as tk
import socket

# Camera IP address and control port
camera_ip = "192.168.0.119"
camera_port = 2000

# Define the camera control commands using byte arrays
move_right_command = bytearray.fromhex('eb901455aadc11300d000006e0000005dc00000000001303')  # Move Right Command
stop_command = bytearray.fromhex('eb901455aadc11300100000000000000000000000000203d')  # Stop Command
move_up_command = bytearray.fromhex('eb901455aadc11300d000005dc000004d80000000000290f')  # Move Up Command
move_left_command = bytearray.fromhex('eb901455aadc11300d000004d8000005dc0000000000290f')  # Move Left Command
move_down_command = bytearray.fromhex('eb901455aadc11300d000005dc000006e000000000001303')  # Move Down Command
home_command = bytearray.fromhex('eb901455aadc113004000000000000000000000000002545')  # Home Command
zoom_stop_command = bytearray.fromhex('eb901455aadc11300f000000000000000000400000006ed9')  # Zoom Stop Command
zoom_in_command = bytearray.fromhex('eb901455aadc11300f000000000000000002600000004cd9')  # Zoom In Command
zoom_out_command = bytearray.fromhex('eb901455aadc11300f000000000000000002200000000c59')  # Zoom Out Command

# Function to send the command
def send_command(command_frame):
    try:
        # Create a TCP connection to the camera
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((camera_ip, camera_port))  # Connect to the camera
            s.sendall(command_frame)              # Send the command
            response = s.recv(1024)               # Receive the camera's response (if any)
            print('Response from camera:', response.hex())
    except Exception as e:
        print(f"Error: {e}")

# Define camera control functions
def move_camera(direction):
    command_map = {
        "up": move_up_command,
        "down": move_down_command,
        "left": move_left_command,
        "right": move_right_command,
        "stop": stop_command,
        "home": home_command,
        "zoom_in": zoom_in_command,
        "zoom_out": zoom_out_command,
        "zoom_stop": zoom_stop_command
    }
    
    if direction in command_map:
        send_command(command_map[direction])  # Send the corresponding command

# Create the Tkinter GUI
app = tk.Tk()
app.title("Viewpro Camera Control")

# Create a frame for button layout
frame = tk.Frame(app)
frame.pack(pady=10)

# Move camera buttons layout
btn_up = tk.Button(frame, text="Up", command=lambda: move_camera("up"))
btn_up.grid(row=0, column=1)  # Top center

btn_down = tk.Button(frame, text="Down", command=lambda: move_camera("down"))
btn_down.grid(row=2, column=1)  # Bottom center

btn_left = tk.Button(frame, text="Left", command=lambda: move_camera("left"))
btn_left.grid(row=1, column=0)  # Middle left

btn_right = tk.Button(frame, text="Right", command=lambda: move_camera("right"))
btn_right.grid(row=1, column=2)  # Middle right

btn_home = tk.Button(frame, text="Home", command=lambda: move_camera("home"))
btn_home.grid(row=1, column=1)  # Center

# Zoom control buttons layout
btn_zoom_out = tk.Button(frame, text="Zoom Out", command=lambda: move_camera("zoom_out"))
btn_zoom_out.grid(row=3, column=0)  # Bottom left

btn_zoom_stop = tk.Button(frame, text="Zoom Stop", command=lambda: move_camera("zoom_stop"))
btn_zoom_stop.grid(row=3, column=1)  # Bottom center

btn_zoom_in = tk.Button(frame, text="Zoom In", command=lambda: move_camera("zoom_in"))
btn_zoom_in.grid(row=3, column=2)  # Bottom right

app.mainloop()
