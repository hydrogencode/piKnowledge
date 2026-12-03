title: Full system information report
keywords: sistem raporu, system report, donanım bilgisi, hardware info, pi bilgileri
1. Model: cat /proc/device-tree/model; OS: cat /etc/os-release; kernel: uname -a.
2. CPU and temperature: lscpu, vcgencmd measure_temp, vcgencmd get_throttled.
3. Memory and disk: free -h, df -h, lsblk.
4. Network: hostname -I, nmcli device status.
5. Summarize the important numbers in plain words.
Pitfalls: dumping huge raw output on the user.
