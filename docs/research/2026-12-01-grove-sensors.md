# Grove sensor catalog — 2026-12-01

Source: https://wiki.seeedstudio.com/Grove_Sensor_Intro/ plus the category pages Sensor_motion, Sensor_sound,
Sensor_liquid, Sensor_barometer, Sensor_biomedicine and Seeed_Gas_Sensor_Selection_Guide. 131 entries in
17 categories.

**Confidence:** the Accelerometer, Light, Touch and Weight rows come only from a summary of the intro page; for
them, "Interface" and "Chip" are unverified. Elsewhere, "?" means the wiki page does not say.

**ESPHome column** is a first pass based on the component directories in the local ESPHome checkout (2026-12-01).
- `name` = a component for that chip exists
- `adc` / `gpio` / `pulse` = generic component (analog value, digital input, pulse counter); calibration is up to the user
- `–` = no component found
- `?` = unclear, check

## Temp & Humi (8)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| AHT20 I2C Industrial Grade Temperature&Humidity Sensor | I2C | AHT20 | `aht10` |
| Temp and Humi Sensor (SHT31) | I2C | SHT31 | `sht3xd` |
| I2C High Accuracy Temp&Humi Sensor (SHT35) | I2C | SHT35 | `sht3xd` |
| Temperature&Humidity Sensor Pro (DHT22) | 1-pin digital | DHT22 | `dht` |
| Temperature&Humidity Sensor (DHT11) | 1-pin digital | DHT11 | `dht` |
| Temperature&Humidity Sensor (DHT20) | I2C | DHT20 (AHT20-based) | `aht10`? |
| Temperature&Humidity Sensor (High-Accuracy & Mini) v1.0 | I2C | TH02 | – |
| Temperature & Humidity Sensor (SHT4x) | I2C | SHT40 | `sht4x` ← used in wifi-airquality (SHT41) |

## Temperature (11)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| 1-Wire Thermocouple Amplifier (MAX31850K) | 1-Wire | MAX31850K | ? |
| I2C Thermocouple Amplifier (MCP9600) | I2C | MCP9600 | `mcp9600` |
| One Wire Temperature Sensor DS18B20 | 1-Wire | DS18B20 | `dallas_temp` |
| High Temperature Sensor | analog | K thermocouple + thermistor | `adc` |
| Thermal Imaging Camera IR-Array MLX90641 | I2C | MLX90641 | – |
| Digital Infrared Temperature Sensor | digital | MLX90615 | – (`mlx90614` is a different chip) |
| Infrared Temperature Sensor | analog | thermopile | `adc` |
| Infrared Temperature Sensor Array (AMG8833) | I2C | AMG8833 | – |
| Temperature Sensor | analog | NCP18WF104F03RC | `adc` + `ntc` |
| Temperature Sensor V1.2 | analog | NCP18WF104F03RC | `adc` + `ntc` |
| I2C High Accuracy Temperature Sensor (MCP9808) | I2C | MCP9808 | `mcp9808` |

## Multiple in one (5)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| SEN5X All in One | I2C | SEN54 | `sen5x` ← SEN55 used in wifi-airquality |
| Temperature Humidity Pressure Gas Sensor (BME680) | I2C | BME680 | `bme680` / `bme68x_bsec2` |
| CO2 & Temperature & Humidity Sensor (SCD41) | I2C | SCD41 | `scd4x` |
| CO2 & Temperature & Humidity Sensor (SCD30) | I2C | SCD30 | `scd30` |
| Light Gesture Color Proximity Sensor (TMG39931) | I2C | TMG39931 | – |

## AI-powered (3)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Vision AI Module | I2C | HX6537-A | – |
| Vision AI Module V2 | I2C/UART | WiseEye2 | – |
| Smart IR Gesture Sensor (PAJ7660) | I2C/SPI | PAJ7660 | – |

## Soil Humidity (2)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Capacitive Moisture Sensor (Corrosion Resistant) | analog | – | `adc` |
| Moisture Sensor | analog | – | `adc` |

## Proximity (8)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Ultrasonic Ranger | 1-pin trig/echo | – | `ultrasonic`? (one shared pin) |
| IR Distance Interrupter v1.2 | digital | RFR-359F | `gpio` |
| TF Mini LiDAR | UART | ToF | ? |
| Doppler Radar | UART | BGT24LTR11 | – |
| Time of Flight Distance Sensor VL53L0X | I2C | VL53L0X | `vl53l0x` |
| 80cm Infrared Proximity Sensor | analog | GP2Y0A21YK | `adc` |
| Gesture V1.0 | I2C | PAJ7620U2 | – |
| Adjustable PIR Motion Sensor | digital | – | `gpio` |

## Air Quality (4)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Laser PM2.5 Sensor (HM3301) | I2C | HM3301 | `hm3301` |
| Dust Sensor | digital pulse | PPD42NS | ? |
| Air Quality Sensor v1.3 | analog | MP503 | `adc` |
| Formaldehyde Sensor | I2C/UART | SFA30 | `sfa30` |

## Gas (16)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Gas Sensor (generic) | analog | – | `adc` |
| Gas Sensor V2 (Multichannel) | I2C | GM102B/302B/502B/702B | `grove_gas_mc_v2` |
| Gas Sensor (MQ2) | analog | MQ2 | `adc` |
| Gas Sensor (MQ3) | analog | MQ3 | `adc` |
| Gas Sensor (MQ5) | analog | MQ5 | `adc` |
| Gas Sensor (MQ9) | analog | MQ9 | `adc` |
| Gas Sensor (O2) | analog | ME2-O2-Ф20 | `adc` |
| Gas O2 Sensor (MIX8410) | analog | MIX8410 | `adc`? |
| Oxygen Sensor Pro (GGC2330-O2) | ? | GGC2330 + MCU | ? |
| Alcohol Sensor | analog | MQ303A | `adc` |
| CO2 Sensor | UART | MH-Z16 | `mhz19`? |
| Smart Air Quality Sensor (SGP41) | I2C | SGP41 | `sgp4x` |
| VOC and eCO2 Gas Sensor (SGP30) | I2C | SGP30 | `sgp30` |
| VOC Gas Sensor (SGP40) | I2C | SGP40 | `sgp4x` |
| HCHO Sensor | analog | WSP2110 | `adc` |
| Multichannel Gas Sensor (v1) | I2C | MiCS-6814 + MCU | – |

## Barometer (8)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Barometer (High-Accuracy) | I2C | HP206F | – |
| Barometer Sensor | I2C | ? | ? |
| Barometer Sensor (BME280) | I2C | BME280 (page shows BMP280) | `bme280_i2c` |
| Barometer Sensor (BMP180) | I2C | BMP180 | `bmp085` |
| Barometer Sensor (BMP280) | I2C/SPI | BMP280 | `bmp280_i2c` |
| Barometer Sensor (SPA06-003) | I2C | SPA06-003 | – |
| High Precision Barometric Pressure Sensor DPS310 | I2C | DPS310 | `dps310` |
| Integrated Pressure Sensor Kit | analog | MPX5700AP | `adc` |

## Accelerometer (10, unverified)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| D7S Vibration Sensor | I2C | D7S | – |
| 3-Axis Digital Accelerometer (±1.5g) | I2C | ? | ? |
| ADXL345 3-Axis Digital Accelerometer (±16g) | I2C | ADXL345 | – |
| 3-Axis Digital Accelerometer (LIS3DHTR) | I2C | LIS3DHTR | `lis3dh` |
| 3-Axis Analog Accelerometer | analog | ADXL335 | `adc` |
| 3-Axis Digital Compass v2.0 | I2C | BMM150 | – |
| 3-Axis Digital Accelerometer ±16g Ultra-low Power (BMA400) | I2C | BMA400 | – |
| 6-Axis Accelerometer&Gyroscope | I2C | ? | ? |
| 6-Axis Accelerometer&Gyroscope (BMI088) | I2C | BMI088 | – |
| IMU 9DOF (lcm20600+AK09918) | I2C | LCM20600 + AK09918 | – |

## Light (9, unverified)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Lightning Sensor AS3935 | I2C/SPI | AS3935 | `as3935_i2c` |
| Digital Light Sensor | I2C | TSL2561 | `tsl2561` |
| Light Sensor | analog | LS06-S | `adc` |
| Sunlight Sensor | I2C | ? (SI1151) | – |
| UV Sensor | analog | GUVA-S12D | `adc` |
| Infrared Receiver | digital | 38 kHz demodulator | `remote_receiver` |
| Line Finder V1.1 | digital | – | `gpio` |
| Flame Sensor | digital | YG1006 | `gpio` |
| Infrared Reflective Sensor | digital | RPR-220 | `gpio` |

## Biometric (9)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Finger-clip Heart Rate Sensor | I2C | PAH8001EI-2G | – |
| Finger-clip Heart Rate Sensor with shell | I2C | – | – |
| EMG Detector | analog | – | `adc` |
| Ear-clip Heart Rate Sensor | digital pulse | – | ? |
| Chest Strap Heart Rate Sensor | digital pulse | – | ? |
| Capacitive Fingerprint Scanner/Sensor | UART | – | ? |
| Fingerprint Sensor | UART | – | `fingerprint_grow`? |
| GSR Sensor | analog | – | `adc` |
| Human Presence Sensor (AK9753) | I2C | AK9753 | – |

## Sound (8)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Sound Sensor | analog | LM386 | `adc` |
| Loudness Sensor | analog | LM2904 | `adc` |
| Speech Recognizer | UART | – | – |
| Sound Recorder | digital | – | – |
| Analog Microphone | analog | MEMS | `adc` (level only) |
| Recorder v2.0 | digital | – | – |
| Offline Voice Recognition | UART | US516P6 | – |
| Heelight Sensor | digital | – | – |

## Touch (6, unverified)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| Touch Sensor | digital | – | `gpio` |
| Rotary Angle Sensor | analog | 10k pot | `adc` |
| Round Force Sensor FSR402 | analog | FSR402 | `adc` |
| 2-Channel Inductive Sensor (LDC1612) | I2C | LDC1612 | – |
| 12 Key Capacitive I2C Touch Sensor V3 (MPR121) | I2C | MPR121 | `mpr121` |
| 12 Channel Capacitive Touch Keypad (ATtiny1616) | UART | ATtiny1616 | – |

## Liquid (10)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| ORP Sensor Kit Pro | ? | – | ? |
| Water Sensor | digital | – | `gpio` |
| Water Level Sensor | I2C | 2× ATtiny | – |
| G1-1/4" Water Flow Sensor | pulse | – | `pulse` |
| PH Sensor Kit (E-201C-Blue) | analog | – | `adc` |
| EC Sensor Kit | analog | – | `adc` |
| TDS Sensor | analog | – | `adc` |
| Turbidity Sensor Meter V1.0 | analog | – | `adc` |
| ORP Sensor Kit (501Z) | analog | – | `adc` |
| PH Sensor | analog | – | `adc` |

## Motion (13)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| PIR Motion Sensor | digital | – | `gpio` |
| Digital PIR Sensor | digital | – | `gpio` |
| Collision Sensor | digital | – | `gpio` |
| Tilt Switch | digital | SW-200D | `gpio` |
| Mini Track Ball | I2C | – | – |
| Mouse Encoder | 2-pin quadrature | – | `rotary_encoder` |
| Piezo Vibration Sensor | digital/analog | LDT0-028 | `gpio` / `adc` |
| Slide Potentiometer | analog | 10k pot | `adc` |
| Optical Rotary Encoder (TCUT1600X01) | 2-pin quadrature | TCUT1600X01 | `rotary_encoder` |
| 12-bit Magnetic Rotary Position Sensor (AS5600) | I2C | AS5600 | `as5600` |
| Vibration Sensor (SW-420) | digital | SW-420 | `gpio` |
| Encoder | 2-pin quadrature | – | `rotary_encoder` |
| Step Counter (BMA456) | I2C | BMA456 | – |

## Weight (1)
| Product | Interface | Chip | ESPHome |
|---|---|---|---|
| ADC for Load Cell (HX711) | 2-pin clock/data | HX711 | `hx711` |

## Seen only in navigation (not counted)
- Color Sensor V3.0 (I2C)
- I2C Touch Sensor (MPR121)

## Rough tally (first pass)
- **Own ESPHome component:** about 30, mostly I2C (SHT3x/4x, AHT20, SCD30/41, SEN5x, BME680/280, BMP180/280,
  DPS310, SGP30/40/41, HM3301, SFA30, VL53L0X, TSL2561, AS3935, MPR121, AS5600, MCP9600/9808, HX711, LIS3DH,
  Multichannel Gas V2, DS18B20, DHT).
- **Generic only (`adc` / `gpio` / `pulse` / `rotary_encoder` / `remote_receiver`):** about 50. A package
  would mostly be a pin plus a sensible filter or calibration.
- **No component:** about 40 (IMUs, Vision AI, gesture, thermal arrays, voice).
