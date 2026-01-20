"""
LiveGauge Dashboard LITE - Configurable Edition
=============================================
Open-source automotive dashboard for Raspberry Pi

Features:
- Real-time OBD2 data display
- 6 configurable gauges (RIGHT-CLICK to customize)
- 10+ available sensors
- Auto-save preferences
- Optimized for Pi 3B+

License: MIT
Author: LiveGauge Automotive Systems
GitHub: https://github.com/thieda1/LiveGauge
"""

import pygame
import math
import time
import json
import os

# Optional OBD imports - handle gracefully if not available
try:
    import obd
    import serial.tools.list_ports
    OBD_AVAILABLE = True
except ImportError:
    OBD_AVAILABLE = False
    print("OBD library not available. Using mock data only.")
    print("Install with: pip install obd pyserial")

# Initialize Pygame with hardware acceleration
pygame.init()
screen = pygame.display.set_mode((800, 480), pygame.HWSURFACE | pygame.DOUBLEBUF)
pygame.display.set_caption("LiveGauge Dashboard LITE - Configurable")
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (50, 50, 50)
DARK_GRAY = (30, 30, 30)
LIGHT_GRAY = (100, 100, 100)
ORANGE = (255, 165, 0)

# Configuration file
CONFIG_FILE = "LiveGauge_lite_config.json"

# Available sensor definitions with OBD commands and display properties
AVAILABLE_SENSORS = {
    'rpm': {
        'label': 'RPM',
        'command': 'RPM',
        'units': '',
        'max_value': 7000,
        'decimal_places': 0,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [(4000, YELLOW), (6000, RED)],
        'warning_type': 'above',
        'description': 'Engine Speed'
    },
    'speed': {
        'label': 'SPD',
        'command': 'SPEED',
        'units': 'MPH',
        'max_value': 160,
        'decimal_places': 0,
        'is_temp': False,
        'is_speed': True,
        'color_zones': [],
        'warning_type': 'above',
        'description': 'Vehicle Speed'
    },
    'coolant_temp': {
        'label': 'ECT',
        'command': 'COOLANT_TEMP',
        'units': '°F',
        'max_value': 250,
        'decimal_places': 0,
        'is_temp': True,
        'is_speed': False,
        'color_zones': [(220, YELLOW), (240, RED)],
        'warning_type': 'above',
        'description': 'Coolant Temperature'
    },
    'intake_temp': {
        'label': 'IAT',
        'command': 'INTAKE_TEMP',
        'units': '°F',
        'max_value': 200,
        'decimal_places': 0,
        'is_temp': True,
        'is_speed': False,
        'color_zones': [(150, YELLOW)],
        'warning_type': 'above',
        'description': 'Intake Air Temperature'
    },
    'throttle': {
        'label': 'THRTL',
        'command': 'THROTTLE_POS',
        'units': '%',
        'max_value': 100,
        'decimal_places': 1,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [],
        'warning_type': 'above',
        'description': 'Throttle Position'
    },
    'engine_load': {
        'label': 'LOAD',
        'command': 'ENGINE_LOAD',
        'units': '%',
        'max_value': 100,
        'decimal_places': 1,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [],
        'warning_type': 'above',
        'description': 'Engine Load'
    },
    'fuel_level': {
        'label': 'FUEL',
        'command': 'FUEL_LEVEL',
        'units': '%',
        'max_value': 100,
        'decimal_places': 0,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [(25, YELLOW), (10, RED)],
        'warning_type': 'below',
        'description': 'Fuel Level'
    },
    'voltage': {
        'label': 'BAT',
        'command': 'ELM_VOLTAGE',
        'units': 'V',
        'max_value': 20,
        'decimal_places': 1,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [(12.0, YELLOW), (11.5, RED)],
        'warning_type': 'below',
        'description': 'Battery Voltage'
    },
    'timing': {
        'label': 'TIMING',
        'command': 'TIMING_ADVANCE',
        'units': '°',
        'max_value': 50,
        'decimal_places': 1,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [],
        'warning_type': 'above',
        'description': 'Ignition Timing'
    },
    'maf': {
        'label': 'MAF',
        'command': 'MAF',
        'units': 'g/s',
        'max_value': 500,
        'decimal_places': 1,
        'is_temp': False,
        'is_speed': False,
        'color_zones': [],
        'warning_type': 'above',
        'description': 'Mass Air Flow'
    }
}

# Default gauge configuration (6 gauges)
DEFAULT_GAUGES = {
    'top_left': 'intake_temp',
    'center_left': 'voltage',
    'bottom_left': 'coolant_temp',
    'top_right': 'rpm',
    'bottom_right': 'speed',
    'fuel_bar': 'fuel_level'
}

# Font cache to avoid reloading fonts every frame
font_cache = {}

def get_cached_font(size):
    """Load and cache fonts to improve performance"""
    if size not in font_cache:
        try:
            font_cache[size] = pygame.font.Font("Race Sport.ttf", size)
        except:
            font_cache[size] = pygame.font.Font(None, size)
    return font_cache[size]

# Pre-load commonly used fonts
FONT_60 = get_cached_font(60)
FONT_30 = get_cached_font(30)
FONT_25 = get_cached_font(25)
FONT_20 = get_cached_font(20)
FONT_18 = get_cached_font(18)
FONT_16 = get_cached_font(16)


# Configuration Manager
class ConfigManager:
    def __init__(self):
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from file"""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r') as f:
                    config = json.load(f)
                    print(f"✓ Loaded gauge configuration")
                    return config
            except Exception as e:
                print(f"Error loading config: {e}")
        
        # Return default config
        return {'gauges': DEFAULT_GAUGES.copy()}
    
    def save_config(self):
        """Save configuration to file"""
        try:
            with open(CONFIG_FILE, 'w') as f:
                json.dump(self.config, f, indent=2)
            print(f"✓ Configuration saved")
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get_gauges(self):
        return self.config.get('gauges', DEFAULT_GAUGES)
    
    def set_gauge(self, position, sensor_key):
        """Change a gauge at given position"""
        if 'gauges' not in self.config:
            self.config['gauges'] = DEFAULT_GAUGES.copy()
        
        self.config['gauges'][position] = sensor_key
        self.save_config()
        print(f"✓ Changed {position} to {sensor_key}")
        return True


config_manager = ConfigManager()


# Mock OBD classes for testing without hardware
class MockOBDValue:
    def __init__(self, magnitude):
        self.magnitude = magnitude


class MockOBDResponse:
    def __init__(self, value):
        self.value = value


class MockOBD:
    """Mock OBD connection for testing without vehicle"""
    def __init__(self):
        self.connected = True

    def is_connected(self):
        return self.connected

    def query(self, cmd):
        t = time.time()
        mock_values = {
            "RPM": 4000 + 3000 * math.sin(t * 0.5),
            "SPEED": 100 + 60 * math.sin(t * 0.5),
            "COOLANT_TEMP": 85 + 15 * math.sin(t * 0.5),
            "INTAKE_TEMP": 70 + 30 * math.sin(t * 0.5),
            "THROTTLE_POS": 30 + 20 * math.sin(t * 0.5),
            "ENGINE_LOAD": 50 + 25 * math.sin(t * 0.5),
            "FUEL_LEVEL": 50 + 50 * math.sin(t * 0.5),
            "ELM_VOLTAGE": 13.5 + 1.5 * math.sin(t * 0.5),
            "TIMING_ADVANCE": 10 + 5 * math.sin(t * 0.5),
            "MAF": 100 + 50 * math.sin(t * 0.5),
        }
        return MockOBDResponse(MockOBDValue(mock_values.get(cmd, 0)))


class MockCommands:
    RPM = "RPM"
    SPEED = "SPEED"
    COOLANT_TEMP = "COOLANT_TEMP"
    INTAKE_TEMP = "INTAKE_TEMP"
    THROTTLE_POS = "THROTTLE_POS"
    ENGINE_LOAD = "ENGINE_LOAD"
    FUEL_LEVEL = "FUEL_LEVEL"
    ELM_VOLTAGE = "ELM_VOLTAGE"
    TIMING_ADVANCE = "TIMING_ADVANCE"
    MAF = "MAF"


# Mock data cache for efficient calculation
class MockDataCache:
    """Cache mock values to reduce CPU usage"""
    def __init__(self):
        self.last_update = 0
        self.update_interval = 1.0 / 30.0  # 30 Hz
        self.values = {}
        self._update_mock_values()
    
    def _update_mock_values(self):
        t = time.time()
        self.values = {
            'timing': 10 + 5 * math.sin(t * 0.5),
            'load': 50 + 25 * math.sin(t * 0.5),
            'throttle': 30 + 20 * math.sin(t * 0.5),
            'maf': 100 + 50 * math.sin(t * 0.5),
            'iat': 70 + 30 * math.sin(t * 0.5),
            'fuel': 50 + 50 * math.sin(t * 0.5),
            'bat': 13.5 + 1.5 * math.sin(t * 0.5),
            'speed': 100 + 60 * math.sin(t * 0.5),
            'ect': 85 + 15 * math.sin(t * 0.5),
            'rpm': 4000 + 3000 * math.sin(t * 0.5)
        }
        self.last_update = t
    
    def get_mock_values(self):
        current_time = time.time()
        if current_time - self.last_update >= self.update_interval:
            self._update_mock_values()
        return self.values


mock_cache = MockDataCache()


# OBD connection setup
def find_obd_port():
    """Auto-detect OBD adapter port"""
    if not OBD_AVAILABLE:
        return None
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if "usbserial" in port.device or "ttyUSB" in port.device or "ttyACM" in port.device:
            print(f"Found potential OBD port: {port.device}")
            return port.device
    print("No OBD port found.")
    return None


# Initialize connection
use_real_data = False
connection = MockOBD()
commands = MockCommands()

if OBD_AVAILABLE:
    port = find_obd_port()
    if port:
        try:
            real_connection = obd.OBD(port)
            if real_connection.is_connected():
                use_real_data = True
                connection = real_connection
                commands = obd.commands
                print("✓ OBD-II connection established!")
        except Exception as e:
            print(f"Failed to connect to OBD: {e}")

if not use_real_data:
    print("Using mock data - Connect OBD adapter for real vehicle data")


def get_value(sensor_key, mock_vals):
    """Get value for a sensor using unified system"""
    sensor = AVAILABLE_SENSORS[sensor_key]
    cmd_name = sensor['command']
    max_value = sensor['max_value']
    
    if use_real_data:
        try:
            cmd = getattr(commands, cmd_name)
            response = connection.query(cmd)
            if response is not None and not response.is_null():
                value = response.value.magnitude
                if sensor['is_temp']:
                    value = (value * 9 / 5) + 32
                elif sensor['is_speed']:
                    value = value * 0.621371
                return min(value, max_value)
            return 0
        except Exception as e:
            return 0
    else:
        # Use mock cache
        mock_key_map = {
            'RPM': 'rpm',
            'SPEED': 'speed',
            'COOLANT_TEMP': 'ect',
            'INTAKE_TEMP': 'iat',
            'THROTTLE_POS': 'throttle',
            'ENGINE_LOAD': 'load',
            'FUEL_LEVEL': 'fuel',
            'ELM_VOLTAGE': 'bat',
            'TIMING_ADVANCE': 'timing',
            'MAF': 'maf'
        }
        mock_key = mock_key_map.get(cmd_name, 'rpm')
        return mock_vals.get(mock_key, 0)


# Text rendering cache
text_cache = {}
text_cache_max_size = 100

def render_cached_text(font, text, color):
    """Cache rendered text surfaces to avoid re-rendering"""
    key = (id(font), text, color)
    if key not in text_cache:
        if len(text_cache) >= text_cache_max_size:
            text_cache.pop(next(iter(text_cache)))
        text_cache[key] = font.render(text, True, color)
    return text_cache[key]


# Static surface cache for backgrounds
static_surface_cache = {}

def get_background_surface(width, height):
    """Cache static background surface"""
    if 'background' not in static_surface_cache:
        surf = pygame.Surface((width, height))
        surf.fill(GRAY)
        static_surface_cache['background'] = surf
    return static_surface_cache['background']


# Gauge positions
GAUGE_POSITIONS = {
    'top_left': (110, 90, 100),       # (x, y, radius)
    'center_left': (280, 240, 100),
    'bottom_left': (110, 370, 100),
    'top_right': (640, 160, 150),     # RPM - larger
    'bottom_right': (640, 347, 125)   # Speed - medium
}

FUEL_BAR_POS = (400, 420, 200, 25)  # (x, y, width, height)


def get_gauge_at_position(mouse_pos):
    """Determine which gauge was clicked"""
    mx, my = mouse_pos
    
    # Check circular gauges
    for position_name, (x, y, radius) in GAUGE_POSITIONS.items():
        distance = math.sqrt((mx - x)**2 + (my - y)**2)
        if distance <= radius + 5:
            return position_name
    
    # Check fuel bar
    fx, fy, fw, fh = FUEL_BAR_POS
    if (fx - fw//2 <= mx <= fx + fw//2 and 
        fy - fh//2 <= my <= fy + fh//2):
        return 'fuel_bar'
    
    return None


class DropdownMenu:
    """Right-click dropdown menu for gauge selection"""
    def __init__(self, x, y, position_name):
        self.x = x
        self.y = y
        self.position_name = position_name
        self.width = 250
        self.item_height = 35
        self.items = list(AVAILABLE_SENSORS.keys())
        self.height = len(self.items) * self.item_height + 30  # +30 for title bar
        self.active = True
        
        # Adjust position to stay on screen
        if self.x + self.width > 800:
            self.x = 800 - self.width
        if self.y + self.height > 480:
            self.y = 480 - self.height
    
    def draw(self, surface):
        """Draw the dropdown menu"""
        # Background with shadow
        shadow_rect = pygame.Rect(self.x + 3, self.y + 3, self.width, self.height)
        pygame.draw.rect(surface, BLACK, shadow_rect)
        
        # Main background
        pygame.draw.rect(surface, DARK_GRAY, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, BLUE, (self.x, self.y, self.width, self.height), 2)
        
        # Title bar
        title_rect = pygame.Rect(self.x, self.y, self.width, 30)
        pygame.draw.rect(surface, BLUE, title_rect)
        title_text = render_cached_text(FONT_16, "Select Sensor", WHITE)
        surface.blit(title_text, (self.x + 10, self.y + 8))
        
        # Current selection
        current_gauges = config_manager.get_gauges()
        current_sensor = current_gauges.get(self.position_name, 'rpm')
        
        # Menu items
        mouse_pos = pygame.mouse.get_pos()
        for i, sensor_key in enumerate(self.items):
            item_y = self.y + 30 + i * self.item_height
            item_rect = pygame.Rect(self.x, item_y, self.width, self.item_height)
            
            # Highlight on hover
            if item_rect.collidepoint(mouse_pos):
                pygame.draw.rect(surface, BLUE, item_rect)
            
            # Highlight current selection
            if sensor_key == current_sensor:
                pygame.draw.rect(surface, (0, 80, 150), item_rect)
                check_mark = render_cached_text(FONT_18, "✓", GREEN)
                surface.blit(check_mark, (self.x + self.width - 30, item_y + 8))
            
            # Sensor info
            sensor = AVAILABLE_SENSORS[sensor_key]
            label_text = f"{sensor['label']}"
            desc_text = f"{sensor['description']} ({sensor['units']})" if sensor['units'] else sensor['description']
            
            label_surface = FONT_18.render(label_text, True, WHITE)
            desc_surface = FONT_16.render(desc_text, True, LIGHT_GRAY)
            
            surface.blit(label_surface, (self.x + 10, item_y + 3))
            surface.blit(desc_surface, (self.x + 10, item_y + 18))
            
            # Divider line
            if i < len(self.items) - 1:
                pygame.draw.line(surface, GRAY, 
                               (self.x, item_y + self.item_height),
                               (self.x + self.width, item_y + self.item_height), 1)
    
    def handle_click(self, mouse_pos):
        """Handle click on menu item"""
        mx, my = mouse_pos
        
        # Check if click is outside menu
        if not (self.x <= mx <= self.x + self.width and 
                self.y <= my <= self.y + self.height):
            self.active = False
            return None
        
        # Ignore clicks on title bar
        if my < self.y + 30:
            return None
        
        # Determine which item was clicked
        relative_y = my - (self.y + 30)
        item_index = int(relative_y / self.item_height)
        
        if 0 <= item_index < len(self.items):
            selected_sensor = self.items[item_index]
            config_manager.set_gauge(self.position_name, selected_sensor)
            self.active = False
            return selected_sensor
        
        return None


def draw_gauge(surface, x, y, radius, value, sensor_key):
    """Draw a configurable gauge"""
    sensor = AVAILABLE_SENSORS[sensor_key]
    max_value = sensor['max_value']
    label = sensor['label']
    units = sensor['units']
    decimal_places = sensor['decimal_places']
    warning_type = sensor.get('warning_type', 'above')
    
    # Background circle
    pygame.draw.circle(surface, (20, 20, 40), (x, y), radius + 5, 0)
    pygame.draw.circle(surface, BLUE, (x, y), radius + 2, 2)

    # Determine arc color based on value and thresholds
    arc_color = BLUE
    
    if warning_type == 'below':
        # For sensors like battery and fuel - warn when value is BELOW threshold
        for threshold, color in reversed(sensor['color_zones']):
            if value <= threshold:
                arc_color = color
                break
    else:
        # For sensors like RPM and temp - warn when value is ABOVE threshold
        for threshold, color in sensor['color_zones']:
            if value >= threshold:
                arc_color = color

    # Draw arc
    angle = (value / max_value) * 270
    start_angle = math.radians(230)
    end_angle = math.radians(250 - angle)
    inner_radius = radius - 5
    pygame.draw.arc(surface, arc_color, 
                    (x - inner_radius, y - inner_radius, inner_radius * 2, inner_radius * 2),
                    end_angle, start_angle, 15)

    # Value text
    value_text = FONT_60.render(f"{value:.{decimal_places}f}", True, WHITE)
    surface.blit(value_text, (x - value_text.get_width() // 2, y - 20))
    
    # Label and units
    label_text = render_cached_text(FONT_25, label, WHITE)
    units_text = render_cached_text(FONT_25, units, WHITE)
    surface.blit(label_text, (x - label_text.get_width() // 2, y + 30))
    surface.blit(units_text, (x - units_text.get_width() // 2, y + 70))


def draw_horizontal_bar(surface, x, y, width, height, value, max_value, label, units=""):
    """Draw horizontal bar gauge (for fuel)"""
    pygame.draw.rect(surface, (20, 20, 40), (x - width // 2, y - height // 2, width, height))
    pygame.draw.rect(surface, BLUE, (x - width // 2, y - height // 2, width, height), 2)
    fill_width = (value / max_value) * (width - 10)
    fill_x = x - width // 2 + 5
    pygame.draw.rect(surface, BLUE, (fill_x, y - height // 2 + 5, fill_width, height - 10))
    
    tick_positions = [0, 0.25, 0.5, 0.75, 1]
    for tick in tick_positions:
        tick_x = x - width // 2 + 5 + (tick * (width - 10))
        pygame.draw.line(surface, WHITE, (tick_x, y + height // 2 + 5), (tick_x, y + height // 2 + 15), 2)
    
    label_text = render_cached_text(FONT_25, label, WHITE)
    units_text = render_cached_text(FONT_25, units, WHITE)
    surface.blit(label_text, (x - label_text.get_width() // 2, y + height // 2 + 20))
    surface.blit(units_text, (x - units_text.get_width() // 2, y + height // 2 + 45))


def draw_main_dashboard(surface, x, y, sensor_values):
    """Draw the main dashboard screen"""
    # Background
    bg = get_background_surface(800, 480)
    surface.blit(bg, (x - 400, y - 200))
    
    # Title
    logo_text = render_cached_text(FONT_30, "LiveGauge LITE", BLUE)
    surface.blit(logo_text, (x - logo_text.get_width() // 2, y - 190))
    
    # OBD status indicator
    status_color = GREEN if use_real_data else YELLOW
    status_text = render_cached_text(FONT_18, "OBD-II" if use_real_data else "MOCK", status_color)
    surface.blit(status_text, (10, 10))
    
    # Hint text
    hint_text = render_cached_text(FONT_16, "💡 Right-click any gauge to customize", ORANGE)
    surface.blit(hint_text, (10, 30))

    # Get current gauge configuration
    current_gauges = config_manager.get_gauges()
    
    # Draw all configured circular gauges
    for position_name, (gx, gy, radius) in GAUGE_POSITIONS.items():
        sensor_key = current_gauges.get(position_name, 'rpm')
        value = sensor_values.get(sensor_key, 0)
        draw_gauge(surface, gx, gy, radius, value, sensor_key)
    
    # Draw fuel bar
    fuel_sensor_key = current_gauges.get('fuel_bar', 'fuel_level')
    fuel_value = sensor_values.get(fuel_sensor_key, 0)
    sensor = AVAILABLE_SENSORS[fuel_sensor_key]
    fx, fy, fw, fh = FUEL_BAR_POS
    draw_horizontal_bar(surface, fx, fy, fw, fh, fuel_value, 
                       sensor['max_value'], sensor['label'], sensor['units'])
    
    # Footer
    footer_text = render_cached_text(FONT_16, 
        "Open Source | github.com/thieda1/LiveGauge-LITE", 
        LIGHT_GRAY)
    surface.blit(footer_text, (x - footer_text.get_width() // 2, 460))


# Main loop
running = True
TARGET_FPS = 30
dropdown_menu = None

# Pre-allocate sensor values dictionary
sensor_values = {}

print("\n" + "="*60)
print("LicwGauge Dashboard LITE - Configurable Gauges")
print("="*60)
print("Controls:")
print("  RIGHT-CLICK - Customize any gauge")
print("  ESC - Exit application")
print("\nCurrent configuration:", config_manager.get_gauges())
print("="*60 + "\n")

while running:
    frame_start = time.time()
    
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            
            # Handle dropdown menu clicks first
            if dropdown_menu and dropdown_menu.active:
                dropdown_menu.handle_click(mouse_pos)
                continue
            
            # Right-click to configure gauge
            if event.button == 3:  # Right mouse button
                gauge_position = get_gauge_at_position(mouse_pos)
                if gauge_position is not None:
                    dropdown_menu = DropdownMenu(mouse_pos[0], mouse_pos[1], gauge_position)
                    print(f"Opening menu for {gauge_position}")

    # Clear screen
    screen.fill(BLACK)

    # Get mock values once per frame
    mock_vals = mock_cache.get_mock_values()

    # Query all sensor values
    for sensor_key in AVAILABLE_SENSORS.keys():
        sensor_values[sensor_key] = get_value(sensor_key, mock_vals)

    # Draw main dashboard
    draw_main_dashboard(screen, 400, 200, sensor_values)

    # Draw dropdown menu if active (always on top)
    if dropdown_menu and dropdown_menu.active:
        dropdown_menu.draw(screen)
    elif dropdown_menu:
        dropdown_menu = None

    # Update display
    pygame.display.flip()
    
    # Frame rate limiting
    elapsed = time.time() - frame_start
    target_frame_time = 1.0 / TARGET_FPS
    if elapsed < target_frame_time:
        time.sleep(target_frame_time - elapsed)

# Cleanup
pygame.quit()
if use_real_data:
    connection.close()

print("\nLiveGauge Dashboard LITE - Closed")
print(f"Final configuration: {config_manager.get_gauges()}")
