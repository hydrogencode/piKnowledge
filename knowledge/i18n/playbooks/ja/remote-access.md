source: 37dfdb458d3f
title: Raspberry Piへのリモートアクセス（SSH、VNC、ファイル共有）
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH: sudo systemctl enable --now ssh; 同じネットワークから ssh USER@PI-ADDRESS で接続します。hostname -I でアドレスを確認してください。
2. リモートデスクトップ: Raspberry Pi OSにはVNCサーバーが含まれています（raspi-config nonint do_vnc 0、またはWaylandではwayvnc）。スマホやPCのVNCビューアアプリを使用します。
3. ファイルのコピー: scp FILE USER@PI-ADDRESS:~/ またはSFTPアプリを使用します。Windows共有の場合はsambaをインストールし、ホーム全体ではなく1つのフォルダを共有します。
4. パスワードは強力に保ち、ルーターでこれらのポートを開放しないでください。自宅外からのアクセスには、代わりにVPNまたはトンネルを使用してください。
5. 復元手段なしで現在の接続が切断されるようなネットワーク設定の変更は絶対に行わないでください。
Pitfalls: 新しいイメージではSSHが無効になっている；Piのアドレスが変更される（ルーターで予約する）；ファイアウォールのルールがポートをブロックしている。
