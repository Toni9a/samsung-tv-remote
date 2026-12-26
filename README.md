# Samsung TV browser remote

On Christmas Day I lost the remote for our Samsung Q7 TV. A few months earlier I had built a simple NFC-controlled TV app for my grandma, so I already had a working way to talk directly to the television over the local network. I reused that pairing to turn my laptop into a remote in a few minutes.

## How it works

A browser interface sends button presses to a small local Python server. The server translates them into Samsung remote-control keys and sends them over an authenticated WebSocket connection to the TV using `samsungtvws`.

```text
Browser remote → Local HTTP server → Samsung WebSocket → TV
```

The TV's local device endpoint on port 8001 confirmed its model and current IP address. Remote commands use the secure WebSocket endpoint on port 8002. Pairing credentials are stored locally in an ignored token file.

## Run locally

Requires Python 3 and a compatible Samsung Tizen TV on the same local network. Tested against a 2017 Samsung Q7C (QA65Q7CAM).

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python remote.py TV_IP_ADDRESS
```

Open [http://localhost:38765](http://localhost:38765). On the first connection, accept the TV's pairing prompt. To reuse an existing pairing, provide its local token file and the original remote name with `--token-file` and `--name`.

The remote includes power, source, navigation, OK, Back, Home, Exit, volume, mute, channel, guide, menu, play and pause. Arrow keys, Enter and Escape also work. The TV must be reachable on the network. Power-on from deep standby depends on the TV configuration and is outside this project's tested scope.

## What I learned

A successful WebSocket handshake does not guarantee that Samsung has authorised a remote session. The first browser-server prototype opened the socket but never received the TV's connection acknowledgement. Recovering the original paired remote identity and token, then switching to the Python client already proven with the Grandma TV project, restored the authenticated session. Volume-up and volume-down commands were successfully sent through the browser server on the real TV.

The server binds to localhost and credentials stay outside the repository. The published version accepts the TV address and pairing information as configuration so it can be used on another compatible television.
