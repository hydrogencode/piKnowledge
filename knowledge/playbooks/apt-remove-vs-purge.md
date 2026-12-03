title: Know the difference between apt remove and apt purge
keywords: apt remove purge farki, konfigurasyon dosyasi silme, paket kaldirma tam temizlik
1. Use apt remove to uninstall a package while keeping its configuration files in place.
2. Use apt purge to remove the package along with its configuration files for a clean slate.
3. Reinstalling after a remove restores the old configuration automatically, which purge would have deleted.
4. Purge a package specifically when you want to reset its settings before reinstalling.
Pitfalls: purging a package you plan to reinstall soon means reconfiguring it from scratch instead of picking up where you left off.
