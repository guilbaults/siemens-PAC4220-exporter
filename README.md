# Siemens PAC4220 Exporter

A Prometheus exporter for Siemens PAC4220 energy meters.

## Overview

This python exporter collects data from Siemens PAC4220 energy meters and exposes it in a format compatible with Prometheus. It retrieves various electrical parameters such as current, voltage, power, frequency, power factor, energy consumption, total harmonic distortion, and distortion current.

## Requirements

- Python 3.6 or higher
- `requests` library for making HTTP requests to the Siemens PAC4220 API

## Output Example

When you access the exporter endpoint, you will receive output similar to the following:

```shell
curl 127.0.0.1:8080/energy-meter.example.com
# HELP siemens_pac4220_current Current in amperes
# TYPE siemens_pac4220_current gauge
siemens_pac4220_current{phase="L1"} 250.265579
siemens_pac4220_current{phase="L2"} 261.318024
siemens_pac4220_current{phase="L3"} 259.70105
siemens_pac4220_current{phase="neutral"} 0.35064
# HELP siemens_pac4220_power Power in watts
# TYPE siemens_pac4220_power gauge
siemens_pac4220_power{phase="L1"} 78053.3125
siemens_pac4220_power{phase="L2"} 89232.234375
siemens_pac4220_power{phase="L3"} 99562.351562
siemens_pac4220_power{phase="sum"} 266847.90625
# HELP siemens_pac4220_voltage Voltage in volts
# TYPE siemens_pac4220_voltage gauge
siemens_pac4220_voltage{phase="L12"} 597.957642
siemens_pac4220_voltage{phase="L23"} 602.526672
siemens_pac4220_voltage{phase="L31"} 602.258362
# HELP siemens_pac4220_frequency Frequency in hertz
# TYPE siemens_pac4220_frequency gauge
siemens_pac4220_frequency 60.010204
# HELP siemens_pac4220_power_factor Power factor
# TYPE siemens_pac4220_power_factor gauge
siemens_pac4220_power_factor{phase="L1"} 0.988182
siemens_pac4220_power_factor{phase="L2"} 0.99689
siemens_pac4220_power_factor{phase="L3"} 0.990893
siemens_pac4220_power_factor{phase="sum"} 0.992092
# HELP siemens_pac4220_energy Energy in watt-hours
# TYPE siemens_pac4220_energy counter
siemens_pac4220_energy{phase="L1"} 180901122.721411
siemens_pac4220_energy{phase="L2"} 213188262.64398
siemens_pac4220_energy{phase="L3"} 237330692.972441
siemens_pac4220_energy{phase="sum"} 631420078.00566
# HELP siemens_pac4220_thd Total harmonic distortion in percent for current
# TYPE siemens_pac4220_thd gauge
siemens_pac4220_thd_I{phase="L1"} 1.917348
siemens_pac4220_thd_I{phase="L2"} 1.844401
siemens_pac4220_thd_I{phase="L3"} 1.974254
# HELP siemens_pac4220_thd Total harmonic distortion in percent for voltage
# TYPE siemens_pac4220_thd gauge
siemens_pac4220_thd_V{phase="L1"} 6.016963
siemens_pac4220_thd_V{phase="L2"} 4.214003
siemens_pac4220_thd_V{phase="L3"} 2.697464
siemens_pac4220_thd_V{phase="L12"} 2.239921
siemens_pac4220_thd_V{phase="L23"} 2.338084
siemens_pac4220_thd_V{phase="L31"} 2.624741
# HELP siemens_pac4220_distortion_current Distortion current in amperes
# TYPE siemens_pac4220_distortion_current gauge
siemens_pac4220_distortion_current{phase="L1"} 4.798463
siemens_pac4220_distortion_current{phase="L2"} 4.819752
siemens_pac4220_distortion_current{phase="L3"} 5.127159
```
