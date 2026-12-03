title: Check for open files before unmounting a drive with lsof
keywords: lsof kullanimi, cikarmadan once dosya kontrolu, mount cikaramiyorum sorunu
1. Run lsof with the mount point path to list processes with open files or handles there.
2. Close or stop the listed processes before attempting to unmount the drive.
3. Retry the unmount once lsof shows no remaining open files on that path.
4. Use fuser as an alternative tool that shows similar information in a different format.
Pitfalls: force-unmounting while files are still open can corrupt data that hadn't finished writing.
