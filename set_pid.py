import socket

# Connection settings - replace with the actual IP and port
GIMBAL_IP = "192.168.2.119"
GIMBAL_PORT = 2000

# Constants for TCP packet structure
HEADER = bytes.fromhex("EB90")  # Constant header
CHECKSUM_POS = -1  # Position of checksum at the end of the packet

# Helper function to calculate checksum as LSB of sum of bytes
def calculate_checksum(data):
    return sum(data) % 256

# Helper function to construct TCP packet with header, length, payload, and checksum
def create_tcp_packet(payload):
    length = len(payload)
    packet = bytearray(HEADER)
    packet.append(length)
    packet.extend(payload)
    checksum = calculate_checksum(payload)
    packet.append(checksum)
    return packet

# Helper function to send command
def send_command(payload):
    packet = create_tcp_packet(payload)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((GIMBAL_IP, GIMBAL_PORT))
        sock.sendall(packet)
        response = sock.recv(1024)  # adjust buffer size if needed
        print("Response:", response.hex())
    return response

# Set power values for Roll, Pitch, and Yaw
def set_power_values(roll=75, pitch=100, yaw=115):
    payload = bytearray.fromhex("3E 1F 10 2F 03 09")
    payload.extend([roll, 0, 0, 0])  # POWER_ROLL value
    payload.extend([0x0A, pitch, 0, 0, 0])  # POWER_PITCH value
    payload.extend([0x0B, yaw, 0, 0, 0])  # POWER_YAW value
    response = send_command(payload)
    return response

# Save settings
def save_settings():
    payload = bytes.fromhex("3E 20 00 20 00")
    response = send_command(payload)
    return response

# Set PID parameters for Roll, Pitch, and Yaw
def set_pid_parameters(roll_p=100, pitch_p=100, yaw_p=120, roll_d=70, pitch_d=70, yaw_d=70, roll_g=2, pitch_g=2, yaw_g=2):
    payload = bytearray.fromhex("3E 1F 2E 4D 09")
    # Add ROLL P value
    payload.extend([0x00, roll_p, 0, 0, 0])
    # Add PITCH P value
    payload.extend([0x01, pitch_p, 0, 0, 0])
    # Add YAW P value
    payload.extend([0x02, yaw_p, 0, 0, 0])
    # Add ROLL D value
    payload.extend([0x06, roll_d, 0, 0, 0])
    # Add PITCH D value
    payload.extend([0x07, pitch_d, 0, 0, 0])
    # Add YAW D value
    payload.extend([0x08, yaw_d, 0, 0, 0])
    # Add ROLL G value
    payload.extend([0x2A, roll_g, 0, 0, 0])
    # Add PITCH G value
    payload.extend([0x2B, pitch_g, 0, 0, 0])
    # Add YAW G value
    payload.extend([0x2C, yaw_g, 0, 0, 0])
    response = send_command(payload)
    return response

# Example Usage:
print("Setting power values for roll=75, pitch=100, yaw=115...")
set_power_values_response = set_power_values(roll=75, pitch=100, yaw=115)
print("Set power values response:", set_power_values_response.hex())

print("Saving power settings...")
save_response = save_settings()
print("Save power settings response:", save_response.hex())

print("Setting PID parameters...")
set_pid_response = set_pid_parameters(
    roll_p=100, pitch_p=100, yaw_p=120, roll_d=70, pitch_d=70, yaw_d=70, roll_g=2, pitch_g=2, yaw_g=2
)
print("Set PID parameters response:", set_pid_response.hex())

print("Saving PID settings...")
save_pid_response = save_settings()
print("Save PID settings response:", save_pid_response.hex())
+