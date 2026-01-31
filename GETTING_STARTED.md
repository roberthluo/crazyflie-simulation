# Getting Started with Crazyflie Simulation

This guide will help you get started with the Crazyflie simulator and prepare for your squirrel-chasing drone project!

## Setup Complete ✅

You have successfully installed:
- Webots R2025a simulator
- Python 3.13.7 with virtual environment
- cflib (Crazyflie Python library)
- OpenCV for computer vision
- NumPy and SciPy for scientific computing

## Quick Start

### 1. Activate Virtual Environment

Every time you open a new terminal, activate the virtual environment:

```bash
cd ~/Github/crazyflie-simulation
source venv/bin/activate
```

You'll see `(venv)` appear in your terminal prompt.

### 2. Run the Webots Simulator

#### Option A: Basic Keyboard Control (Easiest)

1. Launch Webots with the basic world:
```bash
/Applications/Webots.app/Contents/MacOS/webots simulator_files/webots/worlds/crazyflie_world.wbt
```

2. Click on the 3D window to make it active

3. Control the drone with your keyboard:
   - **Arrow keys**: Move horizontally (forward/back/left/right)
   - **Q/E**: Rotate left/right
   - **W/S**: Move up/down

#### Option B: Socket-Based Python Control (Advanced)

1. Launch Webots with the socket controller world:
```bash
/Applications/Webots.app/Contents/MacOS/webots simulator_files/webots/worlds/crazyflie_apartement.wbt
```

2. Make sure the world is using the `crazyflie_controller_py_socket` controller

3. Run the test script:
```bash
source venv/bin/activate
python test_webots_control.py
```

This will perform an automated flight sequence!

### 3. Test Scripts

Two test scripts are available:

#### `test_webots_control.py` - Simulator Control
- Works with Webots simulator via socket connection
- Demonstrates automated flight (takeoff, square pattern, landing)
- **Use this now** to test the simulator

#### `test_cflib.py` - Hardware/cflib Test
- Uses the official Crazyflie Python library (cflib)
- Will work with your physical Crazyflie when it arrives
- Scans for connected Crazyflies
- Includes automated flight demo (commented out by default)

## Project Structure

```
crazyflie-simulation/
├── venv/                          # Python virtual environment
├── simulator_files/
│   └── webots/
│       ├── controllers/           # Drone control scripts
│       ├── worlds/                # Simulation environments
│       └── protos/                # Webots prototypes
├── docs/                          # Documentation
├── test_webots_control.py         # Simulator test script
├── test_cflib.py                  # Hardware test script
└── GETTING_STARTED.md             # This file
```

## Next Steps for Your Squirrel-Chasing Project

### Phase 1: Learn the Basics (Now - Week 1)
1. ✅ Set up simulator (Done!)
2. ✅ Install cflib (Done!)
3. **TODO**: Practice flying in the simulator
4. **TODO**: Experiment with the test scripts
5. **TODO**: Read cflib documentation

### Phase 2: Computer Vision Prep (Week 1-2)
1. Learn OpenCV basics
2. Test object detection models (YOLO, MobileNet)
3. Find or create a squirrel detection dataset
4. Train/fine-tune a lightweight model

### Phase 3: When Hardware Arrives (Week 2+)
1. Set up physical Crazyflie
2. Test basic flight with cflib
3. Test AI deck and camera
4. Port simulator code to hardware

### Phase 4: Integration (Week 3+)
1. Combine vision with flight control
2. Implement chase behavior
3. Add safety features (geofencing, collision avoidance)
4. Test outdoors!

## Useful Resources

- **Bitcraze Documentation**: https://www.bitcraze.io/documentation/
- **cflib API Docs**: https://www.bitcraze.io/documentation/repository/crazyflie-lib-python/
- **Webots Docs**: https://cyberbotics.com/doc/guide/
- **OpenCV Tutorials**: https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html

## Troubleshooting

### Webots won't launch
```bash
# Check if Webots is installed
ls /Applications/Webots.app

# If not found, reinstall:
brew install --cask webots
```

### Python packages not found
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Verify packages
pip list | grep cflib
```

### Socket connection fails
- Make sure Webots is running
- Verify the correct world is loaded (with socket controller)
- Check that port 5000 is not in use by another program

## Commands Cheat Sheet

```bash
# Activate virtual environment
source venv/bin/activate

# Launch simulator (basic)
/Applications/Webots.app/Contents/MacOS/webots simulator_files/webots/worlds/crazyflie_world.wbt

# Launch simulator (apartment with obstacles)
/Applications/Webots.app/Contents/MacOS/webots simulator_files/webots/worlds/crazyflie_apartement.wbt

# Run test script
python test_webots_control.py

# Install new packages
pip install <package-name>

# Deactivate virtual environment
deactivate
```

## Notes

- The Webots deprecation warning is expected - it will work until Sept 2026
- Flight time in simulator is unlimited (unlike real Crazyflie's 5-6 minutes)
- Simulator physics are simplified - real flight will be different
- Practice in simulator first to avoid crashes!

Happy flying! 🚁
