import socket

# Command to be sent to the camera
feedback_command = bytearray.fromhex('eb90053e3d003d00b8')

# Camera IP address and control port
camera_ip = "192.168.0.119"
camera_port = 2000

# Function to send the command to the camera and listen for two packets
def send_command_and_listen(command_frame):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((camera_ip, camera_port))  # Connect to the camera
        s.sendall(command_frame)              # Send the command
        
        combined_response = b''
        packet_count = 0
        max_packets = 2  # We only want the first two packets

        # Loop to receive the specified number of packets
        while packet_count < max_packets:
            response = s.recv(1024)  # Receive a chunk of data (1024 bytes)
            if not response:
                break  # Exit if no more data received
            
            combined_response += response
            packet_count += 1  # Increment the packet count

            # Display the current received packet in hexadecimal format
            print(f"Received packet (hex): {response.hex()}")

        # Display the combined data in hexadecimal format
        print('Combined response from camera (hex):', combined_response.hex())
        hexPacket = combined_response.hex()
        return hexPacket

# Example: Send the specific feedback command and listen for packets
hexPacket = send_command_and_listen(feedback_command)
print(hexPacket)


# Function to parse and display the gimbal feedback packet
def parse_gimbal_feedback(packet):
    # 1. Header (first 4 bytes)
    print("Packet:", packet.hex().upper() ,"Length:", len(packet.hex().upper())/2)
    header = packet[0:4]
    print("Header: ", header.hex().upper(), "Length: ", len(header.hex().upper())/2)

    # 2. Data (next 44 bytes: roll, pitch, yaw status data)
    roll_data = packet[4:22]   # Roll status data (14 bytes)
    pitch_data = packet[22:40] # Pitch status data (14 bytes)
    yaw_data = packet[40:58]   # Yaw status data (14 bytes)
    print("Data Length:", len(packet[4:58].hex())/2 ,"-> Roll: ", len(roll_data.hex().upper())/2, "Pitch:", len(pitch_data.hex().upper())/2, "Yaw:", len(yaw_data.hex().upper())/2)
    print(f"Roll: {roll_data.hex().upper()}",f"Pitch: {pitch_data.hex().upper()}",f"Yaw: {yaw_data.hex().upper()}")

    roll_imu_angle = (int.from_bytes(roll_data[0:2], byteorder='big', signed=True) * 0.02197265625) % 360
    roll_rc_target_angle = (int.from_bytes(roll_data[2:4], byteorder='big', signed=True) * 0.02197265625) % 360
    roll_stator_angle = (int.from_bytes(roll_data[4:8], byteorder='big', signed=False) * 0.02197265625) % 360
    
    pitch_imu_angle = (int.from_bytes(pitch_data[0:2], byteorder='big', signed=True) * 0.02197265625) % 360
    pitch_rc_target_angle = (int.from_bytes(pitch_data[2:4], byteorder='big', signed=True) * 0.02197265625) % 360
    pitch_stator_angle = (int.from_bytes(pitch_data[4:8], byteorder='big', signed=False) * 0.02197265625) % 360
    
    yaw_imu_angle = (int.from_bytes(yaw_data[0:2], byteorder='big', signed=True) * 0.02197265625) % 360
    yaw_rc_target_angle = (int.from_bytes(yaw_data[2:4], byteorder='big', signed=True) * 0.02197265625) % 360
    yaw_stator_angle = (int.from_bytes(yaw_data[4:8], byteorder='big', signed=False) * 0.02197265625) % 360

    print("Roll IMU Angle:", roll_imu_angle, "Roll RC Target Angle:", roll_rc_target_angle, "Roll Stator Angle:", roll_stator_angle)
    print("pitch IMU Angle:", pitch_imu_angle, "Pitch RC Target Angle:", pitch_rc_target_angle, "Pitch Stator Angle:", pitch_stator_angle)    
    print("Yaw IMU Angle:", yaw_imu_angle, "Yaw RC Target Angle:", yaw_rc_target_angle, "Yaw Stator Angle:", yaw_stator_angle)
    
    # 3. Checksum (last byte)
    checksum = packet[-1]
    print(f"Checksum: {checksum:02X}")

# Example gimbal feedback packet (hex string)
# gimbal_feedback_hex = '3E3D367398FF98FFE6FFFF00000000000000001CF71CF728F7FFFF000000000000000088FF88FFF8F6FFFF00000000000000004E'
gimbal_feedback_hex = hexPacket


# Convert hex string to bytes
gimbal_feedback_packet = bytes.fromhex(gimbal_feedback_hex)

# Parse the gimbal feedback packet
parse_gimbal_feedback(gimbal_feedback_packet)