title: Update the Raspberry Pi bootloader firmware
keywords: rpi eeprom update, bootloader guncelleme, firmware yenileme pi, boot sorunlari cozme
1. Run the eeprom update tool to check whether a newer bootloader version is available.
2. Review the changelog before applying, since bootloader updates can change boot behavior.
3. Apply the update and reboot twice to let the new firmware take effect.
4. Verify the new version with the firmware status command after rebooting.
Pitfalls: interrupting power during a bootloader update can leave the board unable to boot.
