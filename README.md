# Device Reachability Checker (Ping Monitor)

A lightweight and practical Python tool designed to check the reachability of multiple devices in a network using ICMP Ping.  
Originally built for monitoring *attendance devices*, but fully applicable to IP cameras, IoT devices, servers, and network equipment.

This script reads a list of IP addresses from a file, pings each one, displays the result, and stores unreachable devices in a separate output file.

---

## 🚀 Features

- 🔍 Ping multiple devices automatically  
- 🟢 Detects which devices are **UP**  
- 🔴 Logs devices that are **DOWN** into an output file  
- 💻 Cross-platform support (**Windows & Linux**)  
- 📄 Clean input/output structure  
- 🧩 Easy to extend for monitoring, alerting, or threading  

---

## 📦 Requirements

- **Python 3.7+**
- No external packages required (uses only built-in modules)

Check Python version:


Before Usage this code please input your IP address in the Devices.txt and then ....
Usage:
python check_devices.py


