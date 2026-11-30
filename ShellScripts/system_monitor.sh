#!/bin/bash

echo "=========================================="
echo "   AUTOMATED SYSTEM HEALTH & REPORT"
echo "=========================================="
echo "Date & Time      : $(date)"
echo "Logged-in User   : $(whoami)"
echo "Current Location : $(pwd)"
echo "System Uptime    : $(uptime -p)"
echo "------------------------------------------"
echo "Disk Space Usage:"
df -h | grep -E '^Filesystem|/mnt/c|/$'
echo "------------------------------------------"
echo "Memory Status:"
free -h
echo "=========================================="
echo "Report Generated Successfully!"