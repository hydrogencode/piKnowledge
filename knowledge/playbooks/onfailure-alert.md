title: Get notified when a service fails
keywords: servis çökünce bildir, onfailure, hata bildirimi
1. Add OnFailure=notify@%n.service to the unit and make a template service that sends a notification.
2. Include the last journal lines in the message.
Pitfalls: alert loops.
