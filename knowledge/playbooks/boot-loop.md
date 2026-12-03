title: Pi does not finish booting
keywords: açılmıyor, boot loop, yeniden başlıyor, takılıyor açılışta, boot problem
1. Watch the LEDs: a steady pattern of green blinks is an error code.
2. Undo recent changes to config.txt or fstab (edit the card on another computer).
3. fstab entries without nofail can stop the boot.
4. Re-flash the card if the system is broken; keep data backups.
Pitfalls: bad fstab entries; weak power.
