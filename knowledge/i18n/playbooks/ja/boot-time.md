source: a4d86cf44c29
タイトル: 起動が遅い原因を特定する
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. 合計時間: systemd-analyze; 最も遅いユニット: systemd-analyze blame | head -20
2. 待機チェーン: systemd-analyze critical-chain
3. 一般的な原因: ネットワーク待機 (NetworkManager-wait-online)、マウント失敗、低速なSDカード
4. 不要なサービスをsudo systemctl disable NAMEで無効化する（事前に動作を確認すること）
落とし穴: デスクトップやエージェントが必要とするサービスを無効化してしまうこと
