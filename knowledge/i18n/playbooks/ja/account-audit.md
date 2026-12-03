source: 7c910c9df92d
title: ログインできるユーザーを確認する
keywords: kullanıcı listesi, hesap denetimi, who can login, last login, son girişler
1. ログインシェルを持つユーザーをリストする: shellでフィルタリングされたgetent passwdを使用する。
2. lastとジャーナル内の失敗した試行で最近のログインを確認する。
3. 誰も使用していないアカウントを削除またはロックする（所有者の同意を得て）。
Pitfalls: デスクトップユーザーをロックしてしまうこと。
