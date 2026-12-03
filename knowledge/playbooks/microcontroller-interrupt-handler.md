title: Keep interrupt handlers short on a microcontroller
keywords: microcontroller interrupt handler, kesme isleyici kisa tutma, ana dongu is birakma
1. Write the interrupt handler to do only the minimum work needed to acknowledge the event.
2. Set a flag or store minimal data, then let the main program loop handle the heavier processing.
3. Avoid calling slow functions, like ones involving delays, directly inside an interrupt handler.
4. Test timing carefully, since a slow handler can cause missed or delayed interrupts elsewhere.
Pitfalls: doing heavy processing directly inside an interrupt handler can block other time-sensitive interrupts from being serviced promptly.
