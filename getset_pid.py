import socket

# Connection settings - replace with the actual IP and port
GIMBAL_IP = "192.168.2.119"
GIMBAL_PORT = 2000

# Define helper function to calculate checksum as LSB of sum of bytes
def calculate_checksum(data):
    return sum(data) % 256

# Define helper function to send command
def send_command(command):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((GIMBAL_IP, GIMBAL_PORT))
        sock.sendall(command)
        response = sock.recv(1024)  # adjust buffer size if needed
        print("Received response:", response.hex())
    return response

# Case 6: Get and Set Power Values for Roll, Pitch, and Yaw
def get_power_values():
    # Command to get power values
    command = bytes.fromhex("3E 40 04 44 03 09 0A 0B 21")
    response = send_command(command)
    return response

def set_power_values(roll=75, pitch=100, yaw=115):
    # Construct command with specified power values
    command = bytearray.fromhex("3E 1F 10 2F 03 09")
    command.extend([roll, 0, 0, 0])  # POWER_ROLL value
    command.extend([0x0A, pitch, 0, 0, 0])  # POWER_PITCH value
    command.extend([0x0B, yaw, 0, 0, 0])  # POWER_YAW value
    checksum = calculate_checksum(command)
    command.append(checksum)
    response = send_command(command)
    return response

def save_settings():
    # Command to save settings
    command = bytes.fromhex("3E 20 00 20 00")
    response = send_command(command)
    return response

# Case 7: Get and Set PID Parameters for Roll, Pitch, and Yaw
def get_pid_parameters():
    # Command to get PID parameters
    command = bytes.fromhex("3E 40 0A 4A 09 00 01 02 06 07 08 2A 2B 2C A2")
    response = send_command(command)
    return response

def set_pid_parameters(roll_p=100, pitch_p=100, yaw_p=120, roll_d=70, pitch_d=70, yaw_d=70, roll_g=2, pitch_g=2, yaw_g=2):
    # Construct command with specified PID parameters
    command = bytearray.fromhex("3E 1F 2E 4D 09")
    # Add ROLL P value
    command.extend([0x00, roll_p, 0, 0, 0])
    # Add PITCH P value
    command.extend([0x01, pitch_p, 0, 0, 0])
    # Add YAW P value
    command.extend([0x02, yaw_p, 0, 0, 0])
    # Add ROLL D value
    command.extend([0x06, roll_d, 0, 0, 0])
    # Add PITCH D value
    command.extend([0x07, pitch_d, 0, 0, 0])
    # Add YAW D value
    command.extend([0x08, yaw_d, 0, 0, 0])
    # Add ROLL G value
    command.extend([0x2A, roll_g, 0, 0, 0])
    # Add PITCH G value
    command.extend([0x2B, pitch_g, 0, 0, 0])
    # Add YAW G value
    command.extend([0x2C, yaw_g, 0, 0, 0])
    # Add checksum
    checksum = calculate_checksum(command)
    command.append(checksum)
    response = send_command(command)
    return response

# Example Usage:
print("Getting current power values...")
power_response = get_power_values()
print("Power values response:", power_response.hex())

print("Setting new power values for roll=75, pitch=100, yaw=115...")
set_power_values_response = set_power_values(roll=75, pitch=100, yaw=115)
print("Set power values response:", set_power_values_response.hex())

print("Saving settings...")
save_response = save_settings()
print("Save settings response:", save_response.hex())

print("Getting current PID parameters...")
pid_response = get_pid_parameters()
print("PID parameters response:", pid_response.hex())

print("Setting new PID parameters...")
set_pid_response = set_pid_parameters(
    roll_p=100, pitch_p=100, yaw_p=120, roll_d=70, pitch_d=70, yaw_d=70, roll_g=2, pitch_g=2, yaw_g=2
)
print("Set PID parameters response:", set_pid_response.hex())

print("Saving settings again...")
save_pid_response = save_settings()
print("Save PID settings response:", save_pid_response.hex())
