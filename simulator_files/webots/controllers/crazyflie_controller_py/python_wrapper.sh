#!/bin/bash
# Wrapper script to use virtual environment Python with Webots

# Path to virtual environment
VENV_PATH="/Users/robertluo/Github/crazyflie-simulation/venv"

# Use the virtual environment's Python
exec "${VENV_PATH}/bin/python3" "$@"
