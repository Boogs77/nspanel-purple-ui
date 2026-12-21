# NSPanel purple interface

A custom purple touch interface for the **Sonoff NSPanel EU** running [ESPHome](https://esphome.io/)
with Home Assistant: the Nextion display project, the ESPHome configuration, the scripts that draw
the pictures and the notes on everything found while building it.

![Design previews](docs/preview.png)

*Design mock-ups drawn by `display/make_images.py` with sample values. The weather page shows its
icon and texts only on the panel.*

## State

- The interface runs on one NSPanel EU in an **Italian, home-specific version**. This repository is
  its **English, generic version**.
- **This version has not been written to a panel.** The display project compiles in Nextion Editor
  1.68.2 without errors or warnings and a few pages were checked in its simulator; the YAML
  validates and compiles with ESPHome 2026.12.1.
- On the panel, the Italian version was written and runs; scenes, alarm, climate, gate and the
  physical buttons were **not tried**. In this version the alarm buttons call the
  `alarm_control_panel` actions directly and every light button uses `homeassistant.turn_on/off`.

## Pages

| # | Page | Content |
|---|---|---|
| 0 | Home | time, date, weather card (opens Weather), alarm, lights on, openings |
| 1 | Lights | seven light buttons with on/off icon, "All off" |
| 2 | Scenes | Night, Day, All off, Arriving |
| 3 | Climate | target and current temperature, -/+, Auto, Comfort, Eco, Off |
| 4 | Alarm | state, Home, Night, Away, Disarm (no code, home/night only) |
| 5 | House | gate, front door, windows, intercom |
| 6 | Music | track, artist, transport and playlist touches (no button leads here) |
| 7 | Energy | solar, home load, grid, battery |
| 8, 9 | Notification, Alarm triggered | full screen with Ok |
| 10 | Boot | shown until the API connects |
| 11 | Weather | coloured icon, temperature, condition, feels like |

## Alarm without a code

The panel disarms only when the alarm is armed **home** or **night**. When it is armed away (or
arming, pending or triggered) Home, Night and Disarm do nothing but show "Code needed", and the
scenes that touch the alarm only switch their lights. This is a limit of the panel's buttons, not of
Home Assistant: keep a code on the alarm itself. Tried on the Italian version; this one is compiled only.

## Screen off

The display switches off after **one minute** without touches and a touch wakes it on the **Home**
page; it also starts on Home. The alarm screen stays lit, and a notification wakes the display.
The timeout is `touch_sleep_timeout` in the YAML. Tried on the Italian version; this one is compiled only.

## Hardware

Sonoff NSPanel EU. Its display is a Nextion **NX4832F035_011** (Discovery series), used as 480x320.
Check yours before writing anything: see [docs/findings.md](docs/findings.md). Other NSPanel
versions were not tried.

## Install

1. Keep a copy of the `.tft` and the ESPHome YAML your panel runs now: that is your way back.
2. Copy `firmware/secrets.yaml.example` to `firmware/secrets.yaml` and fill it in.
3. In `firmware/nspanel-purple.yaml` replace the `substitutions` with your entities. Add the scripts
   of `firmware/ha-scenes.yaml`, with your entities, to Home Assistant.
4. Put `display/nspanel_purple.tft` where `nextion_tft_url` points (for example the `www` folder of
   Home Assistant).
5. Install the firmware. In Home Assistant allow the device to perform actions (ESPHome
   integration, device options).
6. Write the display: disable the panel's ESPHome integration, run
   `python tools/upload_tft.py <panel address> firmware/secrets.yaml`, enable it again.

The mains voltage is inside the panel: switch it off at the breaker before mounting or opening it.

## Changing the interface

- Pictures: edit `display/make_images.py` and run it (Pillow, Windows fonts).
- The Editor compiles pictures from its own encoding, so they must be replaced from the Editor:
  by hand, or with `tools/replace_pictures.py`.
- Components and texts: `display/nspanel_purple.HMI` in Nextion Editor. If component ids change,
  update `display/component_ids.json` and run `python firmware/generate.py`.
- Before committing an edited `.HMI`, run `tools/sanitize_hmi.py`: the Editor keeps deleted pages,
  pictures and texts inside the file.

## Credits and rights

- Base ESPHome firmware for the NSPanel hardware:
  [marcfager/nspanel-mf](https://github.com/marcfager/nspanel-mf). It has **no license**, so the
  rights to it remain with its author.
- `.HMI` reading and writing: nextion-hmi-writer (MIT), not included.
- The `.HMI` and `.tft` embed bitmap fonts made from Arial and the pictures use Segoe UI and Arial,
  both Microsoft fonts: their terms apply to them.
- No license is granted yet.
