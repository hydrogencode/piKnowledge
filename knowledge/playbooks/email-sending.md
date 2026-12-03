title: Send email from scripts
keywords: email gönder, e-posta, send mail, smtp, msmtp, mail bildirimi
1. Use an SMTP account the user provides (an app password, not the main password) with msmtp or Python's smtplib over TLS.
2. Store credentials in a file readable only by the user (mode 600).
3. Send a test message first and check the spam folder.
4. For notifications, push services are often simpler than email.
Pitfalls: providers blocking plain password login; credentials in scripts.
