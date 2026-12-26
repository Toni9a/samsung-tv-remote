# The Christmas Day TV Remote

**Turning a laptop into a working TV remote using an earlier accessibility project.**

## The problem

On Christmas Day, I lost the remote for our Samsung Q7 TV. Earlier in the year I had built an Android app for my grandma that used NFC cards to open her favourite TV content, including Family Feud and Sky News. During that project, I had already worked out how to pair and control the TV over our home network.

Rather than starting again, I recovered that pairing and turned my laptop into a browser-based remote.

## The approach

I found the television's new IP address using its local network API, then built a lightweight remote interface with the controls I needed for normal use. A small Python server translated the buttons into Samsung remote commands and sent them directly to the TV over an authenticated WebSocket connection.

The initial implementation connected to the WebSocket but never received an authorisation acknowledgement. I traced this back to the connection and pairing workflow, recovered the previously verified remote identity and token, and switched to the Python library that had worked in the original Grandma TV project.

## The result

Within a few minutes I had a working remote in my laptop browser, with directional controls, volume, channels, input selection, playback and keyboard shortcuts. I verified the connection and sent both volume-up and volume-down commands to the actual television.

The project is a small example of how an earlier accessibility tool can become useful infrastructure for an everyday problem. The same TV integration that made it easier for my grandma to access her favourite programmes also saved me from having to find a physical remote on Christmas Day.

**Stack** — Python, HTML, CSS, JavaScript, Samsung Tizen WebSocket API, local networking.

**Skills** — Rapid prototyping, hardware integration, protocol debugging, reusing existing software and authentication.
