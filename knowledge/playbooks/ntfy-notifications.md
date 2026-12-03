title: Phone notifications from scripts
keywords: bildirim, notification, telefona bildirim, push notification, ntfy, uyarı gönder
1. ntfy sends push notifications with a simple HTTP POST to a topic; the user installs the ntfy app and subscribes to the same topic.
2. Pick a long random topic name because public topics can be read by anyone who knows the name.
3. Send with curl -d 'message' to the topic URL; add a title header if wanted.
4. Self-host ntfy for private use.
Pitfalls: short guessable topic names exposing messages.
