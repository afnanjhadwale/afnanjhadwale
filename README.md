<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/afnanjhadwale/afnanjhadwale/main/assets/nameplate-compact.svg">
  <img src="assets/nameplate.svg" width="100%" alt="Afnan Jhadwale · Embedded firmware · ARM Cortex-M3, ESP32 and Embedded Linux">
</picture>
</p>

<p align="center">
  <a href="https://afnanjhadwale.github.io/"><strong>Portfolio ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://afnanjhadwale.github.io/Afnan_Jhadwale_Embedded_Developer.pdf"><strong>Résumé (PDF)</strong></a> &nbsp; · &nbsp;
  <a href="https://afnanjhadwale.github.io/#experience">Experience</a> &nbsp; · &nbsp;
  <a href="https://afnanjhadwale.github.io/#lab"><strong>Virtual lab</strong></a> &nbsp; · &nbsp;
  <a href="https://afnanjhadwale.github.io/#notes">Engineering notes</a> &nbsp; · &nbsp;
  <a href="ACTIVITY.md">Recent work</a>
</p>
<p align="center">
  <strong>Embedded Systems Intern at TIF Labs Pvt. Ltd.</strong><br>
  ECE, Class of 2027 &nbsp; · &nbsp; Sir M. Visvesvaraya Institute of Technology, Bengaluru<br>
  <a href="mailto:afnanjhadwale@gmail.com">afnanjhadwale@gmail.com</a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/afnan-jhadwale-b05a05349/">LinkedIn</a>
</p>

I write embedded C and C++ for ARM and ESP32 microcontrollers. I reduced touchscreen wiring from **14 to 8 connections (43% fewer)** by sharing SPI lines and alternating display and touch transfers.

[Explore the ARM peripheral examples](https://github.com/afnanjhadwale/ARM_CORTEX#build-and-check-the-peripheral-examples) · [Trace the FreeRTOS network task](https://github.com/afnanjhadwale/Major_project/blob/main/pump_controller/net_link.h) · [Try automatic watering](https://afnanjhadwale.github.io/#lab-pump)

**[Current internship](https://afnanjhadwale.github.io/#experience) · Sep 2026–present · Extended through April 2027**

I write sensor test firmware with **ESP-IDF and Arduino IDE** and perform hardware testing on ESP32-S3 and Arduino Uno boards, camera and audio modules, and displays. I use serial logs and I²C scans to check which devices respond.

On Raspberry Pi, I’ve used **OpenCV and MediaPipe** to track hands, fingers and body poses. I’ve also explored color detection, optical character recognition (OCR) and local generative AI with Ollama.

**2025 hackathons** &nbsp; · &nbsp; [DSATM · Top 4 of 164 teams](https://github.com/afnanjhadwale/Hackathon_DSATM) &nbsp; · &nbsp; [KLE · Top 10 of 86 teams](https://github.com/afnanjhadwale/Hackathon_KLE_CKD)

## Try the virtual lab

[![ESP32 board guide and browser experiments](assets/lab.svg)](https://afnanjhadwale.github.io/#lab)

| Change an input | Watch what happens |
| --- | --- |
| [Irrigation](https://afnanjhadwale.github.io/#lab-pump) · [Plant Health](https://afnanjhadwale.github.io/#lab-leaf) | Interrupt a watering cycle with rain or compare two recorded scans of the same leaf. |
| [GPIO](https://afnanjhadwale.github.io/#lab-gpio) · [PWM](https://afnanjhadwale.github.io/#lab-pwm) | Toggle one bit of a port mask or adjust a waveform’s duty cycle. |
| [Appliances](https://afnanjhadwale.github.io/#lab-voice) · [MQTT](https://afnanjhadwale.github.io/#lab-mqtt) | Try a gesture or see why a remote command can disappear after a sensor update. |

The [six browser experiments](https://github.com/afnanjhadwale/afnanjhadwale.github.io) use simulations and saved examples. No board or installation required.

## Smart irrigation on the ESP32

Our [final-year project](https://github.com/afnanjhadwale/Major_project) supports five crops. The ESP32 runs a watering model locally. A Flask dashboard tracks tank levels and sensor history, and a separate PyTorch model checks leaf photos.

The team’s [INT8 test results](https://afnanjhadwale.github.io/Major_project/) show **97 correct decisions in 100**. All three errors were missed watering cases.

**Why wait before switching on the pump?** A single spike could start an unnecessary cycle. In automatic mode, the controller checks the model’s score every two seconds. Three consecutive scores **at or above 0.60** allow a start if the tank, rain and timing checks pass. Two **at or below 0.40** stop the pump.

<a href="https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L287-L328">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/afnanjhadwale/afnanjhadwale/main/assets/pump-compact.svg">
    <img src="assets/pump-timing.svg" width="100%" alt="Example after startup. A single high score at 2 seconds is ignored. Three highs start the pump at 10 seconds and two lows stop it at 18 seconds.">
  </picture>
</a>

<details>
<summary><strong>What if it starts raining at 12 seconds?</strong></summary>

The watering score is still high, but the [rain check](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L301-L307) takes priority. If the rain sensor reads at least 30% wetness at that sample, the controller stops the automatic run at **12 seconds**. A timed manual run bypasses the model and rain checks. The [rest timer](https://github.com/afnanjhadwale/Major_project/blob/0244afe4d7ad4ed9df763e156e576844552f794f/pump_controller/pump_controller.ino#L249-L259) then prevents another automatic start for at least a minute.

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

[12 peripheral topics](https://github.com/afnanjhadwale/ARM_CORTEX) · [4 relay channels](https://afnanjhadwale.github.io/#lab-voice) · [5 crop profiles](https://github.com/afnanjhadwale/Major_project) · [3 hackathons](https://afnanjhadwale.github.io/#note-6)

<p align="center">
  <a href="https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home"><img src="assets/linux.svg" width="32%" alt="Embedded Linux on the Cortex-A5"></a>
  <a href="https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation"><img src="assets/gestures.svg" width="32%" alt="ESP32 voice and gesture control"></a>
  <a href="https://github.com/afnanjhadwale/ARM_CORTEX"><img src="assets/cortex.svg" width="32%" alt="Bare-metal C on the LPC1768"></a>
</p>

### [Embedded Linux smart home](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home)

On a PHYTEC Rugged Board A5D2x, my C program reads an AHT25 over I²C and a gas sensor through the ADC. A POSIX thread publishes readings to ThingsBoard. The [telemetry thread](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/9ab590a2cc06f893cd23b8b262b8b7734615ce9e/codes/Project.c#L713-L729) and the [LED command handler](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/9ab590a2cc06f893cd23b8b262b8b7734615ce9e/codes/Project.c#L348-L364) share a mutex so only one calls the MQTT send function at a time.

[Board and sensors](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/main/assets/images/hardware-setup.jpeg) · [I²C read](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/9ab590a2cc06f893cd23b8b262b8b7734615ce9e/codes/Project.c#L105-L165) · [MQTT command handler](https://github.com/afnanjhadwale/Embedded-Linux-Smart-Home/blob/9ab590a2cc06f893cd23b8b262b8b7734615ce9e/codes/Project.c#L179-L250)

### [Voice and gesture control](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation)

The Bluetooth command `fan on 5` starts a five-minute timer. With the MPU6050, a left or right gesture selects one of four appliances. Up and down switch it on and off. The OLED shows which appliance is selected.

[Command parser](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/blob/af6d60d912ecb92c7684f7686a3fc5d65fc61e93/home_automation.ino#L202-L240) · [Timers](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/blob/af6d60d912ecb92c7684f7686a3fc5d65fc61e93/home_automation.ino#L262-L290) · [Gesture loop](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/blob/af6d60d912ecb92c7684f7686a3fc5d65fc61e93/home_automation.ino#L441-L488)

### [ARM Cortex-M3 in bare-metal C](https://github.com/afnanjhadwale/ARM_CORTEX)

I used the LPC1768 manual to configure peripherals through memory-mapped registers. The UART example reads a byte, prints it on the LCD and echoes it back to the terminal until it receives a period.

[UART echo](https://github.com/afnanjhadwale/ARM_CORTEX/blob/main/10.%20UART/UART_RX_TX.c) · [12-bit ADC](https://github.com/afnanjhadwale/ARM_CORTEX/blob/main/4.%20ADC/ADC_TEMP_SENSOR.c) · [SPI display](https://github.com/afnanjhadwale/ARM_CORTEX/blob/main/11.%20SPI/SPI_DECODE.C) · [I²C EEPROM](https://github.com/afnanjhadwale/ARM_CORTEX/blob/main/13.%20I2C/I2C.c)

[Build five LPC1768 examples with Keil](https://github.com/afnanjhadwale/ARM_CORTEX#build-and-check-the-peripheral-examples) · [Inspect simulated I²C faults and UART checks](https://github.com/afnanjhadwale/ARM_CORTEX/blob/main/tests/host/test_peripherals.c)

## AgroSmart at three hackathons in 2025

| Project | Design choice |
| :--- | :--- |
| [DSATM](https://github.com/afnanjhadwale/Hackathon_DSATM)<br>Top 4 of 164 teams | One ESP32 hosts the dashboard and [saves the farmer’s settings to flash](https://github.com/afnanjhadwale/Hackathon_DSATM/blob/main/main.c#L952-L973) so they survive a reboot. |
| [KLE](https://github.com/afnanjhadwale/Hackathon_KLE_CKD)<br>Top 10 of 86 teams | I led the team and worked on the firmware. A field node [posts readings over Wi-Fi](https://github.com/afnanjhadwale/Hackathon_KLE_CKD/blob/main/Field_node.c#L255-L319) to a [second ESP32](https://github.com/afnanjhadwale/Hackathon_KLE_CKD/blob/main/home_node.c#L484-L514), then enters deep sleep for ten minutes. |
| [Smart India Hackathon](https://github.com/afnanjhadwale/SIH2025_AgroSmart)<br>College shortlist | A [multilingual dashboard](https://github.com/afnanjhadwale/SIH2025_AgroSmart/blob/ab49529ddb07a9c1e227f16ba68e38308ed4b29c/script.js#L314-L333) shows simulated readings in English, Hindi and Nepali. |

## Engineering notes

[When a sensor spikes](https://afnanjhadwale.github.io/#note-1) · [Losing Wi-Fi](https://afnanjhadwale.github.io/#note-2) · [One byte, eight LEDs](https://afnanjhadwale.github.io/#note-3) · [MQTT overrides](https://afnanjhadwale.github.io/#note-4) · [Gesture thresholds](https://afnanjhadwale.github.io/#note-5) · [Three AgroSmart designs](https://afnanjhadwale.github.io/#note-6)

[![ARM peripheral checks](https://github.com/afnanjhadwale/ARM_CORTEX/actions/workflows/peripherals.yml/badge.svg)](https://github.com/afnanjhadwale/ARM_CORTEX/actions/workflows/peripherals.yml)
[![Browser lab tests](https://github.com/afnanjhadwale/afnanjhadwale.github.io/actions/workflows/lab.yml/badge.svg)](https://github.com/afnanjhadwale/afnanjhadwale.github.io/actions/workflows/lab.yml)
[![Smart irrigation tests](https://github.com/afnanjhadwale/Major_project/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanjhadwale/Major_project/actions/workflows/tests.yml)
[![ESP32 build](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/actions/workflows/firmware.yml/badge.svg)](https://github.com/afnanjhadwale/ESP32_Voice_-_Gesture_HomeAutomation/actions/workflows/firmware.yml)

<details>
<summary><strong>Contributions, languages and releases</strong></summary>

[![Animated GitHub activity and project language breakdown](assets/activity.svg)](ACTIVITY.md)

[Recent pushes and releases](ACTIVITY.md) · Updated weekly from GitHub’s public data.

</details>

<details>
<summary><strong>Hardware, debugging and training</strong></summary>

- **Firmware** · Embedded C, C++, LPC1768, ESP32-S3, ESP-IDF, Arduino IDE, basic STM32 experiments
- **Debugging** · JTAG, SWD, ST-Link, STM32CubeIDE, Keil µVision, serial logs, oscilloscope, multimeter
- **Hardware** · PCB design, KiCad, sensor interfacing, camera and audio modules, I²C and SPI displays
- **Interfaces** · GPIO, ADC, PWM, UART, SPI, I²C, Bluetooth, Wi-Fi, MQTT, HTTP
- **Software** · Embedded Linux, POSIX threads, MRAA, Python, Flask, SQLite, Edge Impulse, PyTorch, Git
- **Workshops** · LPC1768 at Cranes Varsity, embedded Linux at PHYTEC, Embedded C, FreeRTOS and KiCad at Pantech.ai, and PCB fabrication at Sir MVIT

At a five-day MS Innovations workshop, I assembled a **5-inch FPV quadcopter**, configured the flight controller in Betaflight and tested it in flight.

[Training and experience](https://afnanjhadwale.github.io/#experience) · [Embedded engineering notes](https://github.com/afnanjhadwale/Embedded-Engineer-Journey)

</details>

---

**Working on firmware or connected devices?** [Email me](mailto:afnanjhadwale@gmail.com) or [connect on LinkedIn](https://www.linkedin.com/in/afnan-jhadwale-b05a05349/).
