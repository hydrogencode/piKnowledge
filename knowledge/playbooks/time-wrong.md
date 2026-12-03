title: Clock is wrong
keywords: saat yanlış, wrong time, tarih yanlış, clock wrong, ntp çalışmıyor
1. timedatectl shows time, zone and whether NTP sync is active.
2. Without internet the Pi keeps the last saved time; it fixes itself once online.
3. Set the zone with timedatectl set-timezone.
4. Add an RTC module for offline use.
Pitfalls: certificate errors caused by the wrong clock.
