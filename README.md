# LiveGauge LITE

<div align="center">

![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Raspberry%20Pi-red.svg)

**Open-source configurable OBD2 dashboard for Raspberry Pi**

*Transform your Raspberry Pi into a professional automotive display*

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Customize](#-customize-your-dashboard) • [Hardware](#-hardware-setup) • [Contributing](#-contributing)

![Dashboard Demo](docs/dashboard_demo.gif)

</div>

---

## ✨ Features

### 🎨 **Fully Configurable Gauges**
- **6 customizable gauge positions** - right-click any gauge to change it
- **10+ available sensors** to choose from
- **Auto-save preferences** - your layout persists across restarts
- **Professional dropdown menus** with sensor descriptions

### 📊 **Real-time OBD2 Data**
- Connects to any ELM327 OBD2 adapter (USB or Bluetooth)
- Displays live engine data in real-time
- Color-coded warnings (battery low, engine hot, RPM redline)
- Mock data mode for testing without a vehicle

### ⚡ **Optimized Performance**
- **Hardware-accelerated graphics** for smooth 30 FPS
- **Smart caching** reduces CPU usage (~25% on Pi 3B+)
- Efficient memory footprint (~87 MB)
- Boots in under 4 seconds

### 🎯 **Available Sensors**

| Sensor | Units | Warning Zones | Description |
|--------|-------|---------------|-------------|
| **RPM** | - | Yellow: 4000+, Red: 6000+ | Engine speed |
| **Speed** | MPH | - | Vehicle speed |
| **Coolant Temp** | °F | Yellow: 220°, Red: 240° | Engine temperature |
| **Intake Temp** | °F | Yellow: 150° | Intake air temperature |
| **Throttle Position** | % | - | Accelerator position |
| **Engine Load** | % | - | Calculated engine load |
| **Fuel Level** | % | Yellow: 25%, Red: 10% | Remaining fuel |
| **Battery Voltage** | V | Yellow: 12.0V, Red: 11.5V | Electrical system voltage |
| **Timing Advance** | ° | - | Ignition timing |
| **Mass Air Flow** | g/s | - | Air intake rate |

---

## 🚀 Installation

### Quick Start (5 minutes)

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/livegauge-dashboard.git
cd livegauge-dashboard

# 2. Install dependencies
sudo apt-get update
sudo apt-get install python3-pygame
pip3 install obd pyserial

# 3. Run the dashboard
python3 livegauge_dashboard_lite_final.py
```

That's it! The dashboard will start in mock mode for testing.

### Detailed Installation

#### Prerequisites
- **Raspberry Pi** 3B+ or newer (Pi 4 recommended)
- **Display**: 800x480 resolution (official 7" touchscreen or HDMI)
- **OS**: Raspberry Pi OS (Bullseye or newer)
- **Python**: 3.7 or higher

#### Step-by-Step

1. **Update your system**
   ```bash
   sudo apt-get update
   sudo apt-get upgrade
   ```

2. **Install Python dependencies**
   ```bash
   sudo apt-get install python3-pygame python3-pip
   pip3 install obd pyserial
   ```

3. **Clone repository**
   ```bash
   cd ~
   git clone https://github.com/yourusername/livegauge-dashboard.git
   cd livegauge-dashboard
   ```

4. **Optional: Custom font**
   - Download your preferred font (e.g., "Race Sport.ttf")
   - Place in the `livegauge-dashboard` directory
   - The dashboard will auto-detect and use it

5. **Run the dashboard**
   ```bash
   python3 livegauge_dashboard_lite_final.py
   ```

---

## 🎮 Usage

### Basic Controls

- **ESC** - Exit application
- **RIGHT-CLICK on any gauge** - Open customization menu
- **LEFT-CLICK in dropdown** - Select sensor

### With Real Vehicle Data

1. **Connect OBD2 adapter** to your vehicle's diagnostic port (usually under steering wheel)
2. **Turn ignition ON** (engine can be running or off)
3. **Run dashboard**: `python3 livegauge_dashboard_lite_final.py`
4. Dashboard auto-detects adapter and displays real data

**Status indicator:**
- 🟢 **"OBD-II"** (green) = Connected to vehicle
- 🟡 **"MOCK"** (yellow) = Test mode (no adapter)

### Testing Without Vehicle (Mock Mode)

Simply run the dashboard without an OBD adapter:
```bash
python3 livegauge_dashboard_lite_final.py
```

You'll see realistic simulated data - perfect for:
- Testing the interface
- Trying different gauge layouts
- Taking screenshots
- Development

---

## 🎨 Customize Your Dashboard

### How to Customize Gauges

<div align="center">

![Customization Demo](docs/customize_demo.gif)

</div>

1. **Right-click any gauge** (circular or fuel bar)
2. **Dropdown menu appears** showing all available sensors
3. **Click a sensor** to assign it to that gauge
4. **Done!** Your choice is saved automatically

### Example Configurations

#### Turbocharged Car Setup
```
Top Left:     Engine Load
Center Left:  Throttle Position  
Bottom Left:  Coolant Temp
Top Right:    RPM (large)
Bottom Right: Speed
Fuel Bar:     Fuel Level
```

#### Track Day Setup
```
Top Left:     Intake Air Temp
Center Left:  Timing Advance
Bottom Left:  Coolant Temp
Top Right:    RPM (large)
Bottom Right: Speed
Fuel Bar:     Fuel Level
```

#### Diagnostic Setup
```
Top Left:     Battery Voltage
Center Left:  Mass Air Flow
Bottom Left:  Coolant Temp
Top Right:    Engine Load
Bottom Right: Throttle Position
Fuel Bar:     Fuel Level
```

### Configuration File

Your preferences are saved to `livegauge_lite_config.json`:

```json
{
  "gauges": {
    "top_left": "intake_temp",
    "center_left": "voltage",
    "bottom_left": "coolant_temp",
    "top_right": "rpm",
    "bottom_right": "speed",
    "fuel_bar": "fuel_level"
  }
}
```

**Backup/Share:**
```bash
# Backup your configuration
cp livegauge_lite_config.json livegauge_lite_config.backup

# Share with another Pi
scp livegauge_lite_config.json pi@192.168.1.100:~/livegauge-dashboard/
```

---

## 🔧 Hardware Setup

### Required Hardware

| Component | Specification | Notes |
|-----------|--------------|-------|
| **Raspberry Pi** | 3B+ or newer | Pi 4 recommended for best performance |
| **Display** | 800x480 resolution | Official 7" touchscreen or any HDMI display |
| **OBD2 Adapter** | ELM327 compatible | USB or Bluetooth |
| **Power Supply** | 5V 2.5A minimum | Official Pi adapter recommended |
| **microSD Card** | 16GB+ Class 10 | For OS and data |

### Recommended Hardware

- **Cooling**: Heatsink or fan (dashboard runs continuously)
- **Case**: Protective case for automotive environment
- **USB Hub**: Powered hub if using multiple USB devices
- **Mount**: Dashboard or windshield mount

### OBD2 Adapter Compatibility

✅ **Tested & Working:**
- BAFX Products USB OBD2 Scanner
- OBDLink SX (USB)
- Veepeak USB OBD2 Scanner
- Generic ELM327 Bluetooth adapters

⚠️ **Known Issues:**
- Very cheap (<$10) Bluetooth adapters may have connectivity issues
- WiFi adapters not currently supported

### Wiring Diagram

```
┌─────────────────┐
│   Raspberry Pi  │
│                 │
│  [USB] ────────────► OBD2 Adapter ────► Vehicle OBD2 Port
│  [HDMI]────────────► Display
│  [Power]───────────► 5V Power Supply
└─────────────────┘
```

### Finding Your Vehicle's OBD2 Port

Most vehicles (1996+) have an OBD2 port located:
- Under the steering wheel (most common)
- Near the center console
- Under the dashboard driver's side
- In the glove compartment

Look for a **16-pin trapezoid connector**.

---

## 🛠️ Troubleshooting

### OBD Adapter Not Detected

**Symptom**: Dashboard shows "MOCK" even with adapter connected

**Solutions:**
```bash
# Check if adapter is detected
ls /dev/tty*
# Look for /dev/ttyUSB0 or /dev/ttyACM0

# Check USB devices
lsusb

# Add user to dialout group (for serial port access)
sudo usermod -a -G dialout $USER
sudo reboot

# Try different USB port
# Ensure vehicle ignition is ON
```

### Poor Performance / Choppy Graphics

**Symptom**: Dashboard runs slowly or drops frames

**Solutions:**
```bash
# Check CPU temperature
vcgencmd measure_temp

# If over 70°C, add cooling
# Close other applications
# Optional: Overclock (advanced users)
sudo nano /boot/config.txt
# Add: arm_freq=1400
```

### Display Issues

**Symptom**: Wrong resolution or display doesn't work

**Solutions:**
```bash
# For official touchscreen
sudo nano /boot/config.txt
# Add: lcd_rotate=2  (if upside down)

# For HDMI displays
# Dashboard auto-scales to any resolution
# Check HDMI cable connection
```

### Bluetooth Adapter Pairing

**Symptom**: Can't connect to Bluetooth OBD2 adapter

**Solutions:**
```bash
# Use bluetoothctl
sudo bluetoothctl
scan on
# Wait for your adapter to appear (e.g., "OBD-II" or "OBDII")
pair XX:XX:XX:XX:XX:XX  # Use your adapter's MAC address
trust XX:XX:XX:XX:XX:XX
connect XX:XX:XX:XX:XX:XX
exit

# Adapter should now be at /dev/rfcomm0
```

### Configuration File Corruption

**Symptom**: Dashboard crashes on startup or gauges don't save

**Solutions:**
```bash
# Delete config file to reset to defaults
rm livegauge_lite_config.json

# Restore from backup
cp livegauge_lite_config.backup livegauge_lite_config.json
```

---

## 🚗 Auto-Start on Boot

To run the dashboard automatically when your Pi boots:

### Method 1: rc.local (Simple)

```bash
sudo nano /etc/rc.local
```

Add before `exit 0`:
```bash
# Start LiveGauge Dashboard
cd /home/pi/livegauge-dashboard
python3 livegauge_dashboard_lite_final.py &
```

### Method 2: systemd Service (Recommended)

Create a service file:
```bash
sudo nano /etc/systemd/system/livegauge-dashboard.service
```

Add:
```ini
[Unit]
Description=LiveGauge Dashboard
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/livegauge-dashboard
ExecStart=/usr/bin/python3 /home/pi/livegauge-dashboard/livegauge_dashboard_lite_final.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable livegauge-dashboard.service
sudo systemctl start livegauge-dashboard.service

# Check status
sudo systemctl status livegauge-dashboard.service
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

Found a bug? Please [open an issue](https://github.com/yourusername/livegauge-dashboard/issues) with:
- Description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)
- System info (Pi model, OS version, Python version)

### Suggesting Features

Have an idea? [Open an issue](https://github.com/yourusername/livegauge-dashboard/issues) with the `enhancement` label:
- What feature you'd like
- Why it would be useful
- How it should work

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Test on actual Pi hardware
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

**Guidelines:**
- Follow PEP 8 style
- Comment complex code
- Keep functions focused
- Test on Raspberry Pi 3B+ or newer
- Maintain 30 FPS performance

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

---

## 📊 Performance Metrics

Tested on Raspberry Pi 3B+:

| Metric | Value |
|--------|-------|
| **CPU Usage** | ~25-27% (single core) |
| **RAM Usage** | ~87 MB |
| **Frame Rate** | Solid 30 FPS |
| **Boot Time** | ~3-4 seconds |
| **OBD Query Rate** | ~10 Hz (adapter dependent) |
| **Power Draw** | ~2.5W (Pi + display) |

---

## 🌟 PRO Version

Want even more features? Check out **LiveGauge Dashboard PRO**:

### PRO Features
- ✨ **3 Full Screens** - Dashboard, DTC Diagnostics, Advanced Parameters
- 💾 **Unlimited Data Logging** - Export to CSV for analysis
- 🔍 **DTC Management** - Read and clear diagnostic trouble codes
- 📊 **Advanced Engine Parameters** - Timing, Load, Throttle, MAF, and more
- 🏁 **Track Mode** - Lap timing with GPS integration (coming soon)
- 📈 **Performance Metrics** - 0-60, quarter-mile times (coming soon)
- 🛠️ **Professional Export** - Cosworth Pi Toolbox & MoTeC i2 Pro formats
- 🎯 **Priority Support** - Direct assistance and feature requests

[Learn More About PRO →](https://livegaugedashboard.com/pro) | [Purchase License - $49.99](https://livegaugedashboard.com/buy)

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

You are free to:
- ✅ Use commercially
- ✅ Modify
- ✅ Distribute
- ✅ Use privately

**Just include the copyright notice and license text.**

---

## 🙏 Acknowledgments

- **python-OBD** - Excellent OBD2 library by Brendan Whitfield
- **Pygame** - Cross-platform game development library
- **Community Contributors** - Thank you for your feedback and contributions!
- **All the enthusiasts** who tested and provided valuable feedback

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/livegauge-dashboard/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/livegauge-dashboard/discussions)
- **Email**: support@livegaugedashboard.com
- **Documentation**: [Full Docs](https://github.com/yourusername/livegauge-dashboard/wiki)

---

## 🗺️ Roadmap

### v2.1 (Next Release)
- [ ] Additional sensor support (oil pressure, boost)
- [ ] Multiple gauge layout options
- [ ] Theme/color customization
- [ ] Touchscreen controls

### v2.2 (Future)
- [ ] GPS speed overlay
- [ ] Warning threshold customization
- [ ] Data playback mode
- [ ] Multi-language support

### v3.0 (Vision)
- [ ] CAN bus direct support
- [ ] Custom sensor configuration
- [ ] Plugin system for extensions
- [ ] Mobile app companion

---

## ⭐ Star This Repo

If you find this project useful, please consider giving it a star! It helps others discover the project.

---

<div align="center">

**Made with ❤️ for automotive enthusiasts**

[⭐ Star](https://github.com/yourusername/livegauge-dashboard) • [🐛 Report Bug](https://github.com/yourusername/livegauge-dashboard/issues) • [💡 Request Feature](https://github.com/yourusername/livegauge-dashboard/issues) • [💬 Discuss](https://github.com/yourusername/livegauge-dashboard/discussions)

![Footer](docs/footer.png)

</div>
