# Quick Start Guide

Get your LiveGauge Dashboard running in 5 minutes! ⚡

## 🚀 Super Quick Start (3 Commands)

```bash
git clone https://github.com/yourusername/livegauge-dashboard.git
cd livegauge-dashboard
pip3 install pygame obd pyserial && python3 livegauge_dashboard_lite_final.py
```

Done! The dashboard will start in mock mode for testing.

---

## 📋 Step-by-Step Guide

### 1. Install Dependencies (2 minutes)

```bash
# Update your Pi
sudo apt-get update

# Install Pygame (graphics library)
sudo apt-get install python3-pygame

# Install OBD libraries
pip3 install obd pyserial
```

### 2. Get the Code (30 seconds)

```bash
# Clone from GitHub
git clone https://github.com/yourusername/livegauge-dashboard.git

# Enter directory
cd livegauge-dashboard
```

### 3. Run It! (10 seconds)

```bash
python3 livegauge_dashboard_lite_final.py
```

You should see the dashboard with animated mock data!

---

## 🎮 First Time Using It

### What You'll See

```
┌─────────────────────────────────────────┐
│ livegauge LITE                             │
│ 🟡 MOCK                                 │
│ 💡 Right-click any gauge to customize  │
│                                         │
│  ┌────┐              ┌──────┐          │
│  │IAT │              │ RPM  │          │
│  │ 85 │              │ 5500 │          │
│  └────┘  ┌────┐      └──────┘          │
│          │BAT │      ┌──────┐          │
│  ┌────┐  │13.8│      │SPEED │          │
│  │ECT │  └────┘      │  65  │          │
│  │195 │              └──────┘          │
│  └────┘  ═══FUEL═══                    │
│          ▓▓▓▓░░░░░░                     │
└─────────────────────────────────────────┘
```

### Try These Actions

1. **Right-click the RPM gauge**
   - Dropdown menu appears
   - Try selecting "Throttle Position"
   - Gauge changes instantly!

2. **Right-click the fuel bar**
   - Select "Battery Voltage"
   - Now it shows voltage instead!

3. **Exit**
   - Press ESC key
   - Your changes are saved!

4. **Run again**
   - Your custom layout is remembered!

---

## 🚗 Connect to Real Vehicle

### You'll Need

1. **OBD2 Adapter** - ELM327 compatible (USB recommended for beginners)
2. **Your vehicle** with ignition ON

### Steps

1. **Find your vehicle's OBD2 port**
   - Usually under the steering wheel
   - 16-pin trapezoid connector
   - Check your owner's manual if needed

2. **Plug in OBD adapter**
   - USB: Plug into Pi, then into vehicle
   - Bluetooth: Pair first (see full README)

3. **Turn ignition ON**
   - Engine can be running or off
   - Just needs ignition power

4. **Run dashboard**
   ```bash
   python3 livegauge_dashboard_lite_final.py
   ```

5. **Look for green "OBD-II" indicator**
   - 🟢 = Connected!
   - 🟡 = Mock mode (check connections)

---

## ⚙️ Auto-Start on Boot

Want the dashboard to run when your Pi boots?

```bash
# Edit rc.local
sudo nano /etc/rc.local

# Add this line BEFORE "exit 0":
cd /home/pi/livegauge-dashboard && python3 livegauge_dashboard_lite_final.py &

# Save and exit (Ctrl+X, Y, Enter)
# Reboot to test
sudo reboot
```

---

## 🎨 Customize Your Layout

### Example: Track Day Setup

Right-click gauges and select:
- **Top Left**: Intake Air Temp (monitor heat)
- **Center Left**: Timing Advance (watch for knock)
- **Bottom Left**: Coolant Temp (prevent overheating)
- **Top Right**: RPM (shift light!)
- **Bottom Right**: Speed
- **Fuel Bar**: Fuel Level (don't run out!)

### Example: Diagnostic Setup

Right-click gauges and select:
- **Top Left**: Battery Voltage
- **Center Left**: Mass Air Flow
- **Bottom Left**: Coolant Temp
- **Top Right**: Engine Load
- **Bottom Right**: Throttle Position
- **Fuel Bar**: Fuel Level

---

## ❓ Common Issues

### "No module named 'pygame'"
```bash
sudo apt-get install python3-pygame
```

### "No module named 'obd'"
```bash
pip3 install obd pyserial
```

### OBD adapter not detected
```bash
# Check if it's plugged in
lsusb

# Check serial ports
ls /dev/tty*

# Add yourself to dialout group
sudo usermod -a -G dialout $USER
sudo reboot
```

### Dashboard is slow
```bash
# Check temperature
vcgencmd measure_temp

# If over 70°C, add cooling
# Close other applications
```

---

## 🎓 Next Steps

### Want More Features?

Check out **LiveGauge Dashboard PRO**:
- 3 full screens
- DTC diagnostics (read & clear codes)
- Data logging to CSV
- Advanced parameters
- And more!

[Learn about PRO →](https://livegaugedashboard.com/pro)

### Want to Contribute?

- Read [CONTRIBUTING.md](CONTRIBUTING.md)
- Check [open issues](https://github.com/yourusername/livegauge-dashboard/issues)
- Join [discussions](https://github.com/yourusername/livegauge-dashboard/discussions)

### Need Help?

- **Documentation**: [Full README](README.md)
- **Issues**: [Report a bug](https://github.com/yourusername/livegauge-dashboard/issues)
- **Chat**: [GitHub Discussions](https://github.com/yourusername/livegauge-dashboard/discussions)

---

## 📚 Learn More

### Recommended Reading
- [OBD-II Explained](https://en.wikipedia.org/wiki/On-board_diagnostics)
- [Raspberry Pi Getting Started](https://www.raspberrypi.org/documentation/)
- [ELM327 Commands](https://www.elmelectronics.com/wp-content/uploads/2017/01/ELM327DS.pdf)

### Video Tutorials (Coming Soon)
- Installing on Raspberry Pi
- Customizing gauges
- Troubleshooting connection issues
- Mounting in your vehicle

---

**🎉 Congratulations!**

You're now running LiveGauge Dashboard! Enjoy your new digital gauge cluster.

Questions? Open an issue or discussion on GitHub. Happy driving! 🚗💨
