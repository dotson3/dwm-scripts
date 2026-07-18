# dwm-scripts

Two small, dependency-free helpers for [dwm](https://dwm.suckless.org). Suckless-friendly: no pip, no rebuild.

## dwm_status.py
Generates a `CPU / MEM / NET` status string and sets the root window name (what dwm shows in the bar) via `xsetroot`. Without X it just prints — so you can test it anywhere.
```
python3 dwm_status.py            # one shot
python3 dwm_status.py --loop 5   # update every 5s
```

## dmenu_launch.py
Discovers apps from bin dirs (+ common GUI apps), lets you fuzzy-pick via `dmenu`, and launches the choice. Without `dmenu` it prints the candidate list.
```
python3 dmenu_launch.py                 # from discovered apps
ls /usr/bin | python3 dmenu_launch.py   # from a piped list
```

## Tested
- `dwm_status.py` → prints `CPU x%  MEM y%  NET ⇅ zK/s` headless
- `dmenu_launch.py` → lists candidates when dmenu absent

## ☕ Support
Free and open. If they helped: https://www.paypal.com/paypalme/ddotson321
