#!/usr/bin/env python3

import subprocess

def run(cmd):
    return subprocess.getoutput(cmd)

print("====SYSTEM INFO====")
print("USER    :  ", run("whoami"))
print("HOSTNAME:  ", run("hostname"))
print("UPTIME  :  ", run ("uptime -p"))
print("DISK    :  ", run("df -h / | tail -1"))
print("MEMORY  :  ", run("free -h | head -2"))