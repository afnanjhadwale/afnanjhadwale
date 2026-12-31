<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/afnanjhadwale/afnanjhadwale/main/assets/nameplate-compact.svg">
  <img src="assets/nameplate.svg" width="100%" alt="Afnan Jhadwale · Embedded firmware · ARM Cortex-M3, ESP32 and Embedded Linux">
</picture>
</p>

<p align="center">
  <strong>Open to firmware and IoT internships</strong><br>
  ECE, Class of 2027 &nbsp; · &nbsp; Sir M. Visvesvaraya Institute of Technology, Bengaluru<br>
  <a href="mailto:afnanjhadwale@gmail.com">afnanjhadwale@gmail.com</a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/afnanjhadwale-b05a05349/">LinkedIn</a>
</p>

I write C and C++ for microcontrollers and Linux boards. I work on the decisions a device makes locally, from filtering a noisy sensor reading to keeping a pump under control when Wi-Fi drops.

## Smart irrigation on the ESP32

Our [final-year project](https://github.com/afnanjhadwale/Major_project) supports five crops. The ESP32 runs a watering model locally. A Flask dashboard tracks tank levels and sensor history, and a separate PyTorch model checks leaf photos.

**Why wait before switching on the pump?** A single spike could start an unnecessary cycle. Every two seconds, the controller checks the model’s score. Three consecutive scores **at or above 0.60** allow a start. Two **at or below 0.40** stop the pump.

<a href="https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L287-L328">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/afnanjhadwale/afnanjhadwale/main/assets/pump-compact.svg">
    <img src="assets/pump-timing.svg" width="100%" alt="Example after startup. A single high score at 2 seconds is ignored. Three highs start the pump at 10 seconds and two lows stop it at 18 seconds.">
  </picture>
</a>

<details>
<summary><strong>What if it starts raining at 12 seconds?</strong></summary>

The watering score is still high, but the [rain check](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L301-L307) takes priority. If the rain sensor reads at least 30% wetness at that sample, the controller stops the automatic run at **12 seconds**. The [rest timer](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L249-L259) then prevents another automatic start for at least a minute.

</details>

<details>
<summary><strong>What if the tank sensor goes silent?</strong></summary>

An invalid distance [blocks a new start](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L318-L327) immediately. During an automatic run, [two consecutive low or invalid readings](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L287-L307) stop the pump. The separate [15-second run limit](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L91-L104) still applies.

</details>

<details>
<summary><strong>Watch the dashboard with simulated readings</strong></summary>

[![Dashboard walkthrough with simulated telemetry, tank planning and history](https://raw.githubusercontent.com/afnanjhadwale/Major_project/main/docs/images/dashboard-tour.gif)](https://github.com/afnanjhadwale/Major_project#try-the-dashboard)

[Run it without a board](https://github.com/afnanjhadwale/Major_project#try-the-dashboard) · [See the hardware](https://github.com/afnanjhadwale/Major_project/blob/main/docs/hardware.md)

</details>

[Controller code](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L287-L328) &nbsp; · &nbsp; [Telegram walkthrough](https://github.com/afnanjhadwale/Major_project#agrosmart-on-telegram) &nbsp; · &nbsp; [Plant Health walkthrough](https://github.com/afnanjhadwale/Major_project#plant-health) &nbsp; · &nbsp; [Interactive results](https://afnanjhadwale.github.io/Major_project/)

## More hardware projects

<p align="center">
  <a href="https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home"><img src="assets/linux.svg" width="32%" alt="Embedded Linux on the Cortex-A5"></a>
  <a href="https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation"><img src="assets/gestures.svg" width="32%" alt="ESP32 voice and gesture control"></a>
  <a href="https://github.com/afnanjhadwale/ARM_CORTEX"><img src="assets/cortex.svg" width="32%" alt="Bare-metal C on the LPC1768"></a>
</p>

### [Embedded Linux smart home](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home)

On a PHYTEC Rugged Board, my C program reads an AHT25 over I²C and a gas sensor through the ADC. It drives an LED locally and publishes readings to ThingsBoard over MQTT. The dashboard can also send a command back to switch the LED.

[Board and sensors](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/main/assets/images/hardware-setup.jpeg) · [I²C read](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/9ab590a2cc06f893cd23b8b262b8b7734615ce9e/codes/Project.c#L105-L165) · [MQTT command handler](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/9ab590a2cc06f893cd23b8b262b8b7734615ce9e/codes/Project.c#L179-L250)

### [Voice and gesture control](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation)

The Bluetooth command `fan on 5` starts a five-minute timer. With the MPU6050, a left or right gesture selects one of four appliances. Up and down switch it on and off. The OLED shows which appliance is selected.

[Command parser](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/blob/af6d60d912ecb92c7684f7686a3fc5d65fc61e93/home_automation.ino#L202-L240) · [Timers](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/blob/af6d60d912ecb92c7684f7686a3fc5d65fc61e93/home_automation.ino#L262-L290) · [Gesture loop](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/blob/af6d60d912ecb92c7684f7686a3fc5d65fc61e93/home_automation.ino#L441-L488)

### [ARM Cortex-M3 in bare-metal C](https://github.com/afnanjhadwale/ARM_CORTEX)

I wrote register-level examples for the LPC1768 across 12 topics. A good place to start is the UART loop. It reads a byte, prints it on the LCD and echoes it back to the terminal until it receives a period.

[UART echo](https://github.com/afnanjhadwale/ARM_CORTEX/blob/2b0653896cb897789b4b363280dee8c7a6f76e7d/10.%20UART/UART_RX_TX.c#L13-L24) · [12-bit ADC](https://github.com/afnanjhadwale/ARM_CORTEX/blob/2b0653896cb897789b4b363280dee8c7a6f76e7d/4.%20ADC/ADC_TEMP_SENSOR.c#L13-L41) · [SPI display](https://github.com/afnanjhadwale/ARM_CORTEX/blob/2b0653896cb897789b4b363280dee8c7a6f76e7d/11.%20SPI/SPI_DECODE.C#L7-L33) · [I²C EEPROM](https://github.com/afnanjhadwale/ARM_CORTEX/blob/2b0653896cb897789b4b363280dee8c7a6f76e7d/13.%20I2C/I2C.c#L74-L116)

## AgroSmart at three hackathons

| Project | Design choice |
| :--- | :--- |
| [Smart India Hackathon 2025](https://github.com/afnanjhadwale/SIH2025_AgroSmart) | A [multilingual dashboard](https://github.com/afnanjhadwale/SIH2025_AgroSmart/blob/ab49529ddb07a9c1e227f16ba68e38308ed4b29c/script.js#L314-L333) shows simulated readings in English, Hindi and Nepali. |
| [DSATM](https://github.com/afnanjhadwale/Hackathon_DSATM) | One ESP32 hosts the dashboard and [saves the farmer’s settings to flash](https://github.com/afnanjhadwale/Hackathon_DSATM/blob/d17e0c58f1fc4fd65cb93857934a54b5f625ae97/main.c#L952-L973) so they survive a reboot. |
| [KLE](https://github.com/afnanjhadwale/Hackathon_KLE_CKD) | A field node [posts readings over Wi-Fi](https://github.com/afnanjhadwale/Hackathon_KLE_CKD/blob/e4c0f8fa73ecd9b6360d08e559957784df3f6d96/Field_node.c#L255-L319) to a [second ESP32](https://github.com/afnanjhadwale/Hackathon_KLE_CKD/blob/e4c0f8fa73ecd9b6360d08e559957784df3f6d96/home_node.c#L484-L514), then enters deep sleep for ten minutes. |

<details>
<summary><strong>Tools, coursework and training</strong></summary>

- **Firmware** · Embedded C, C++, Keil µVision, Flash Magic, Arduino IDE, Git
- **Interfaces** · GPIO, ADC, PWM, UART, SPI, I²C, Bluetooth, Wi-Fi, MQTT
- **Software** · Embedded Linux, MRAA, Python, Flask, SQLite, JavaScript, Chart.js, Edge Impulse, PyTorch
- **Training** · Embedded C Programming, Electronics and PCB Fabrication Workshop, Embedded System Design and IoT Masterclass, Microsoft AI Fundamentals, AWS Solutions Architecture Job Simulation via Forage

I’m studying FreeRTOS, STM32 and SystemVerilog. [Embedded engineering notes](https://github.com/afnanjhadwale/Embedded-Engineer-Journey)

</details>

---

**Working on firmware or connected devices?** [Email me](mailto:afnanjhadwale@gmail.com) or [connect on LinkedIn](https://www.linkedin.com/in/afnanjhadwale-b05a05349/).
