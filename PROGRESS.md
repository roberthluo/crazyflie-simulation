# Crazyflie Simulation Progress

**Date:** 2026-01-31
**Project:** Crazyflie Drone Simulation with Python Control

---

## ✅ Completed Today

### 1. Environment Setup
- ✅ Webots R2025a simulator installed and running
- ✅ Python 3.13.7 virtual environment configured
- ✅ Required packages installed:
  - cflib (Crazyflie Python library)
  - OpenCV for computer vision
  - NumPy and SciPy for scientific computing

### 2. Simulation Testing
- ✅ Successfully ran keyboard-controlled flight in Webots
- ✅ Successfully ran automated Python-controlled flight via socket connection
- ✅ Tested automated flight sequence:
  - Takeoff
  - Square pattern flight (forward → left → backward → right)
  - 360-degree rotation
  - Landing

### 3. GitHub Repository Setup
- ✅ Created GitHub repository: https://github.com/roberthluo/crazyflie-simulation
- ✅ Configured git with correct username (roberthluo)
- ✅ Pushed custom code including:
  - GETTING_STARTED.md documentation
  - test_webots_control.py (automated flight demo)
  - test_cflib.py (hardware testing script)
  - Modified Webots world files for socket control

---

## 🚀 How to Run the Simulation

### Quick Start

1. **Activate virtual environment:**
   ```bash
   cd ~/Github/crazyflie-simulation
   source venv/bin/activate
   ```

2. **Launch Webots:**
   ```bash
   /Applications/Webots.app/Contents/MacOS/webots simulator_files/webots/worlds/crazyflie_apartement.wbt &
   ```

3. **Run automated flight:**
   ```bash
   python test_webots_control.py
   ```

### Alternative: Keyboard Control

1. **Launch basic world:**
   ```bash
   /Applications/Webots.app/Contents/MacOS/webots simulator_files/webots/worlds/crazyflie_world.wbt
   ```

2. **Controls:**
   - Arrow keys: Move horizontally
   - Q/E: Rotate left/right
   - W/S: Move up/down

---

## 📁 Project Structure

```
crazyflie-simulation/
├── GETTING_STARTED.md           # Comprehensive setup guide
├── PROGRESS.md                  # This file - session progress tracker
├── test_webots_control.py       # Python flight automation script
├── test_cflib.py                # Hardware testing (for physical drone)
├── venv/                        # Python virtual environment
├── simulator_files/
│   └── webots/
│       ├── controllers/         # Drone control scripts
│       ├── worlds/              # Simulation environments
│       └── protos/              # Webots prototypes
└── docs/                        # Documentation

```

---

## 🎯 Current Status

### Working Features
- ✅ Socket-based Python control of Crazyflie in Webots
- ✅ Real-time position/orientation feedback
- ✅ Velocity-based movement commands (forward, sideways, up, yaw)
- ✅ Automated flight sequences

### Test Scripts
1. **test_webots_control.py** - Main simulation control
   - WebotsConnection class for socket communication
   - automated_flight_demo() function
   - Real-time pose tracking

2. **test_cflib.py** - Hardware preparation (ready for physical drone)

---

## 📝 Next Steps for Squirrel-Chasing Project

### Phase 1: Practice & Learning (Current - Week 1)
- [x] Set up simulator ✅
- [x] Test basic flight ✅
- [ ] Modify flight patterns in test_webots_control.py
- [ ] Experiment with different velocities and maneuvers
- [ ] Read cflib documentation

### Phase 2: Computer Vision Prep (Week 1-2)
- [ ] Learn OpenCV basics
- [ ] Research object detection models (YOLO, MobileNet)
- [ ] Find/create squirrel detection dataset
- [ ] Test lightweight models for real-time detection

### Phase 3: Hardware Integration (Week 2+)
- [ ] Set up physical Crazyflie when it arrives
- [ ] Test basic flight with cflib
- [ ] Test AI deck and camera functionality
- [ ] Port simulator code to hardware

### Phase 4: Vision-Based Flight (Week 3+)
- [ ] Integrate camera feed with flight control
- [ ] Implement object tracking algorithms
- [ ] Develop chase behavior logic
- [ ] Add safety features (geofencing, collision avoidance)

---

## 🛠️ Technical Details

### Socket Connection
- **Host:** 127.0.0.1
- **Port:** 5000
- **Protocol:** Binary struct format
  - Receive: 6 floats (x, y, z, roll, pitch, yaw)
  - Send: 4 floats (forward, sideways, up, yaw_rate)
- **Update Rate:** 100 Hz

### Velocity Control Parameters
- Forward/Sideways: m/s (tested at ±0.3 m/s)
- Vertical (up): m/s (tested at ±0.3 m/s)
- Yaw rate: rad/s (tested at 1.0 rad/s)

---

## 📚 Useful Resources

- **Repository:** https://github.com/roberthluo/crazyflie-simulation
- **Bitcraze Docs:** https://www.bitcraze.io/documentation/
- **cflib API:** https://www.bitcraze.io/documentation/repository/crazyflie-lib-python/
- **Webots Docs:** https://cyberbotics.com/doc/guide/
- **OpenCV Tutorials:** https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html

---

## 🐛 Known Issues & Solutions

### Issue: Connection timeout
**Solution:** Make sure Webots is running with the apartment world loaded

### Issue: Socket already in use
**Solution:** Kill any existing connections:
```bash
pkill -f Webots
lsof -ti:5000 | xargs kill -9
```

### Issue: Virtual environment not activated
**Solution:** Run `source venv/bin/activate` first

---

## 💡 Ideas for Future Experiments

1. **Custom Flight Patterns**
   - Figure-8 pattern
   - Spiral ascent/descent
   - Obstacle avoidance course

2. **Vision Integration**
   - Add camera simulation in Webots
   - Color-based object tracking
   - Motion detection algorithms

3. **Autonomous Behaviors**
   - Waypoint navigation
   - Return-to-home function
   - Automatic landing zones

---

## 📊 Session Summary

**Time Spent:** ~1 hour
**Commits Made:** 1
**Files Created:** 4
**Flight Tests:** 2 successful
**Status:** Ready for development ✅

---

**Last Updated:** 2026-01-31 by roberthluo
