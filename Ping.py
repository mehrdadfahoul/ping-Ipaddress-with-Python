#Mehrdad-Fahoul

import subprocess
import platform

input_file = "devices.txt"
output_file = "down_devices.txt"


def ping_host(ip):
    """True Or false IP address"""
    param = "-n" if platform.system().lower() == "windows" else "-c"
    cmd = ["ping", param, "1", ip]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode == 0


def main():
    with open(input_file, "r") as f:
        ip_list = [line.strip() for line in f if line.strip()]

    down_list = []

    print("\n🔍 Loading waite Please...\n")

    for ip in ip_list:
        print(f"Pinging {ip} ...", end=" ")

        if ping_host(ip):
            print("✔ UP")
        else:
            print("❌ DOWN")
            down_list.append(ip)

    
    if down_list:
        with open(output_file, "w") as f:
            for ip in down_list:
                f.write(ip + "\n")

        print(f"\n⚠ The Devices are not replaying the PING {output_file} Save On the File.")
    else:
        print("\n The Devices are replying the Ping ✔")


if __name__ == "__main__":
    main()
