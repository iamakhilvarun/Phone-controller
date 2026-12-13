<h1 align="center">Racing Controller</h1>
 
<p align="center">
  <b>Turn your phone into a wireless Xbox 360 controller for PC racing games.</b>
</p>
 
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-6.1-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/Channels-WebSockets-44B78B?style=for-the-badge" alt="Django Channels">
  <img src="https://img.shields.io/badge/Daphne-ASGI-5C2D91?style=for-the-badge" alt="Daphne">
</p>
 
<p align="center">
  <img src="https://img.shields.io/badge/vgamepad-Virtual_Xbox_360-107C10?style=for-the-badge&logo=xbox&logoColor=white" alt="vgamepad">
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JS-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="Frontend">
</p>
 
---
 
## Introduction
 
- Open a web page on your **phone**
- Tap **GAS**, **BRAKE**, **LEFT**, **RIGHT**
- Your **PC** sees a real **Xbox 360 controller**
- Any game with Xbox controller support just works
 
&nbsp;
 
| Feature | Details |
| :--- | :--- |
| **Wireless** | Phone and PC talk over your home Wi-Fi |
| **No app install** | Runs in the phone's browser |
| **Multi-touch** | Steer and accelerate at the same time |
| **Keyboard testing** | `W` `A` `S` `D` on the PC |
| **Safety watchdog** | Controller resets if the phone goes silent |
 
---
 
## Setup
 
### 1. Requirements
 
- [x] Windows 10 or 11
- [x] Python 3.12 or newer
- [x] [ViGEmBus driver](https://github.com/nefarius/ViGEmBus/releases) (install once)
- [x] Phone and PC on the **same Wi-Fi**
 
&nbsp;
 
### 2. Install
 
```bash
git clone <your-repo-url>
cd controller
```
 
```bash
python -m venv .venv
```
 
```bash
.venv\Scripts\activate
```
 
```bash
pip install -r requirements.txt
```
 
```bash
python manage.py migrate
```
 
&nbsp;
 
### 3. Run
 
```bash
python manage.py runserver 0.0.0.0:8000
```
 
&nbsp;
 
### 4. Connect your phone
 
1. Find the PC's IPv4 address:
 
   ```bash
   ipconfig
   ```
 
2. Open this on your phone:
 
   ```
   http://<PC-IPv4-address>:8000
   ```
 
3. Wait for the status to say **Connected**
 
4. Launch your game **after** connecting
 
&nbsp;
 
> **Note:** Testing on the PC only? Open `http://127.0.0.1:8000` and use `W` `A` `S` `D`.
 
---
 
## About the Project
 
### Tech Stack
 
| Layer | Technology |
| :--- | :--- |
| **Backend** | Django 6.1 |
| **Realtime** | Channels + WebSockets |
| **Server** | Daphne (ASGI) |
| **Virtual controller** | vgamepad + ViGEmBus |
| **Frontend** | HTML, CSS, vanilla JavaScript |
 
&nbsp;
 
### How It Works
 
```
Phone -> WebSocket -> Django + Channels -> vgamepad -> Game
```
 
| Step | What happens |
| :--- | :--- |
| **Phone** | Buttons set the input state |
| **WebSocket** | State is sent every 50 ms as JSON |
| **Django + Channels** | `PadConsumer` reads each message |
| **vgamepad** | Updates the virtual Xbox 360 controller |
| **Game** | Reads it like a real controller |
 
&nbsp;
 
- Full state is sent every time, so a lost message fixes itself
- **Watchdog** resets everything after 0.5 s of silence
- **Disconnect** releases the controller
 
&nbsp;
 
### Controls
 
| Input | Xbox 360 | Keyboard |
| :--- | :--- | :---: |
| **GAS** | Right trigger | `W` |
| **BRAKE** | Left trigger | `S` |
| **LEFT** | Left stick, pushed left | `A` |
| **RIGHT** | Left stick, pushed right | `D` |
 
&nbsp;
 
### Modes
 
| Mode | Sends | Use for |
| :--- | :--- | :--- |
| **standard** | Triggers + stick X | Real games |
| **simple** | Standard + stick Y + `A` / `B` | Basic browser games |
 
&nbsp;
 
### Project Structure
 
| Path | Purpose |
| :--- | :--- |
| `manage.py` | Django entry point |
| `requirements.txt` | Python dependencies |
| `controller_site/settings.py` | Project settings |
| `controller_site/urls.py` | HTTP routes |
| `controller_site/asgi.py` | HTTP + WebSocket routing |
| `pad/consumers.py` | `PadConsumer`: input -> virtual gamepad |
| `pad/routing.py` | WebSocket route `ws/pad/` |
| `pad/views.py` | Serves the controller page |
| `pad/urls.py` | App routes |
| `pad/templates/pad/index.html` | Touch and keyboard UI |
 
&nbsp;
 
### Troubleshooting
 
| Problem | Fix |
| :--- | :--- |
| Phone can't load the page | Same Wi-Fi, server on `0.0.0.0:8000`, allow Python in Windows Firewall |
| `DisallowedHost` | Check `ALLOWED_HOSTS` in `settings.py` |
| Game ignores the pad | Connect the phone first, then launch the game |
| Gas does nothing in a browser game | Switch to **simple** mode |
| Camera moves in a game | Use **standard** mode and rebind in the game's controller settings |
| Two controllers showing | Close any other program running a virtual pad |
  
### Test the Controller
 
- `Win` + `R` -> `joy.cpl` -> Properties
- Or any online gamepad tester (press a button on the phone first)
 
### Security
 
- No login, any device on your Wi-Fi can connect
- `ALLOWED_HOSTS = ["*"]` is for home testing only
- Never expose port `8000` to the internet
 
### Roadmap
 
- [ ] Smooth steering
- [ ] Tilt steering (needs HTTPS on phones)
- [ ] Full Xbox button layout
 