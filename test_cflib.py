#!/usr/bin/env python3
"""
Simple test script for Crazyflie Python library (cflib)
This demonstrates basic connection and flight control
"""

import logging
import time
import cflib.crtp
from cflib.crazyflie import Crazyflie
from cflib.crazyflie.syncCrazyflie import SyncCrazyflie
from cflib.positioning.motion_commander import MotionCommander

# URI to the Crazyflie to connect to
# For real hardware with radio, use: 'radio://0/80/2M/E7E7E7E7E7'
# For simulator or USB, adjust accordingly
URI = 'radio://0/80/2M/E7E7E7E7E7'

# Only output errors from the logging framework
logging.basicConfig(level=logging.ERROR)

def simple_flight_test():
    """
    Simple example of automated flight:
    - Take off
    - Move in a square pattern
    - Land
    """
    print("Initializing drivers...")
    cflib.crtp.init_drivers()

    print(f"Connecting to Crazyflie at {URI}...")

    try:
        with SyncCrazyflie(URI, cf=Crazyflie(rw_cache='./cache')) as scf:
            print("Connected!")
            print("Starting flight sequence in 2 seconds...")
            time.sleep(2)

            with MotionCommander(scf) as mc:
                print("Taking off...")
                time.sleep(1)

                print("Moving forward...")
                mc.forward(0.5, velocity=0.2)
                time.sleep(1)

                print("Moving left...")
                mc.left(0.5, velocity=0.2)
                time.sleep(1)

                print("Moving back...")
                mc.back(0.5, velocity=0.2)
                time.sleep(1)

                print("Moving right...")
                mc.right(0.5, velocity=0.2)
                time.sleep(1)

                print("Landing...")
                # The MotionCommander will automatically land when exiting the context

            print("Flight complete!")

    except Exception as e:
        print(f"Error: {e}")
        print("\nNote: This script requires a physical Crazyflie or simulator connection.")
        print("To use with Webots simulator, you need to use the socket controller.")

def scan_for_crazyflies():
    """
    Scan for available Crazyflies
    """
    print("Scanning for Crazyflies...")
    cflib.crtp.init_drivers()
    available = cflib.crtp.scan_interfaces()

    print(f"Found {len(available)} Crazyflie(s):")
    for i in available:
        print(f"  - {i[0]}")

    if len(available) == 0:
        print("\nNo Crazyflies found!")
        print("Make sure your Crazyflie is:")
        print("  1. Powered on")
        print("  2. Radio dongle (Crazyradio PA) is plugged in")
        print("  3. Within range")

if __name__ == '__main__':
    print("=" * 50)
    print("Crazyflie Test Script")
    print("=" * 50)
    print()

    # First, scan for available Crazyflies
    scan_for_crazyflies()

    print("\n" + "=" * 50)
    print("To run flight test, uncomment the line below:")
    print("=" * 50)
    # Uncomment the next line when you're ready to test flight
    # simple_flight_test()
