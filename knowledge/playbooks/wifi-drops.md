title: Wi-Fi keeps disconnecting
keywords: wifi kopuyor, wifi drops, bağlantı kesiliyor, internet gidip geliyor, unstable wifi
1. Check signal: nmcli device wifi list (signal column) and dmesg for brcmfmac errors.
2. Turn off Wi-Fi power saving: nmcli connection modify NAME wifi.powersave 2.
3. Move closer or use Ethernet; metal cases weaken the signal.
4. Check power supply problems too.
Pitfalls: power saving on by default; 2.4 GHz interference.
