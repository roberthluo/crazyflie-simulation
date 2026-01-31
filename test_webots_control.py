#!/usr/bin/env python3
"""
Test script for controlling Crazyflie in Webots simulator
Uses the socket-based controller to send commands
"""

import socket
import struct
import time
import threading

class WebotsConnection:
    """
    Simple connection to Webots Crazyflie simulator via socket
    """
    def __init__(self, host='127.0.0.1', port=5000):
        self.host = host
        self.port = port
        self.sock = None
        self.is_open = False
        self.pose = (0, 0, 0, 0, 0, 0)  # x, y, z, roll, pitch, yaw
        self.velocities = (0, 0, 0, 0)  # forward, sideways, up, yaw_rate
        self._thread = None

    def connect(self):
        """Connect to the Webots simulator"""
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
            self.sock.connect((self.host, self.port))
            self.is_open = True

            # Start communication thread
            self._thread = threading.Thread(target=self._communication_loop, daemon=True)
            self._thread.start()

            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False

    def disconnect(self):
        """Disconnect from the simulator"""
        self.is_open = False
        if self.sock:
            self.sock.close()

    def _communication_loop(self):
        """Background thread for continuous communication with simulator"""
        while self.is_open:
            try:
                # Receive pose data (6 floats = 24 bytes)
                data = self.sock.recv(24)
                if len(data) == 24:
                    self.pose = struct.unpack('ffffff', data)

                # Send velocity commands (4 floats = 16 bytes)
                self.sock.send(struct.pack('ffff', *self.velocities))

            except Exception as e:
                if self.is_open:
                    print(f"Communication error: {e}")
                break

            time.sleep(0.01)  # 100 Hz update rate

    def set_velocity(self, forward=0, sideways=0, up=0, yaw_rate=0):
        """
        Set desired velocities

        Args:
            forward: Forward velocity (m/s, positive = forward)
            sideways: Sideways velocity (m/s, positive = left)
            up: Vertical velocity (m/s, positive = up)
            yaw_rate: Yaw rate (rad/s, positive = counterclockwise)
        """
        self.velocities = (forward, sideways, up, yaw_rate)

    def get_position(self):
        """Get current position (x, y, z)"""
        return self.pose[:3]

    def get_orientation(self):
        """Get current orientation (roll, pitch, yaw)"""
        return self.pose[3:]

def automated_flight_demo(conn):
    """
    Demonstrate automated flight sequence
    """
    print("\n" + "=" * 50)
    print("Starting Automated Flight Demo")
    print("=" * 50)

    # Takeoff
    print("Taking off...")
    conn.set_velocity(up=0.3)
    time.sleep(3)
    conn.set_velocity()
    time.sleep(0.5)

    # Square pattern
    print("Flying in a square pattern...")

    # Forward
    print("  Moving forward...")
    conn.set_velocity(forward=0.3)
    time.sleep(2)
    conn.set_velocity()
    time.sleep(0.5)

    # Left
    print("  Moving left...")
    conn.set_velocity(sideways=0.3)
    time.sleep(2)
    conn.set_velocity()
    time.sleep(0.5)

    # Backward
    print("  Moving backward...")
    conn.set_velocity(forward=-0.3)
    time.sleep(2)
    conn.set_velocity()
    time.sleep(0.5)

    # Right
    print("  Moving right...")
    conn.set_velocity(sideways=-0.3)
    time.sleep(2)
    conn.set_velocity()
    time.sleep(0.5)

    # Rotate
    print("Rotating 360 degrees...")
    conn.set_velocity(yaw_rate=1.0)
    time.sleep(6)
    conn.set_velocity()
    time.sleep(0.5)

    # Land
    print("Landing...")
    conn.set_velocity(up=-0.3)
    time.sleep(3)
    conn.set_velocity()

    print("\nFlight demo complete!")

def main():
    """Main function"""
    print("=" * 50)
    print("Webots Crazyflie Control Test")
    print("=" * 50)
    print()
    print("Instructions:")
    print("1. Make sure Webots is running")
    print("2. Load the crazyflie_controller_py_socket world")
    print("3. Run this script")
    print()

    # Create connection
    conn = WebotsConnection()

    print("Connecting to Webots simulator...")
    if not conn.connect():
        print("\nFailed to connect!")
        print("Make sure:")
        print("  - Webots is running")
        print("  - The world with socket controller is loaded")
        print("  - No other program is connected to port 5000")
        return

    print("Connected successfully!")
    time.sleep(1)

    try:
        # Run automated flight demo
        automated_flight_demo(conn)

        # Print final position
        x, y, z = conn.get_position()
        roll, pitch, yaw = conn.get_orientation()
        print(f"\nFinal position: x={x:.2f}, y={y:.2f}, z={z:.2f}")
        print(f"Final orientation: yaw={yaw:.2f} rad")

    except KeyboardInterrupt:
        print("\nInterrupted by user")
    finally:
        print("\nDisconnecting...")
        conn.disconnect()
        print("Done!")

if __name__ == '__main__':
    main()
