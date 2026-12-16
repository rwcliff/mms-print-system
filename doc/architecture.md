# System Architecture
 - The __kiosk__ is a low-power touchscreen device that hosts the ui in `webui`.
 - The __server__ is a multi-use virtualization host responsible for hosting (prusa-connect)[www.github.com/prusa3d/prusa-connect].
 - The __switch__ is a cisco 48-port managed ethernet switch used to interconnect all relevant devices.
## __switch__
 - port 1 is configured for 802.1Q VLAN trunking.
  - this port is connected to the __server__.
  - this port allows for individual switch ports to be connected to individual virtual machines.
 - port 2 is configured for VLAN 209 and is used to connect to the __kiosk__.
 - port 3 is configured for VLAN 1 and is used to bridge the __server__ to the internet.
 - ports 4-11 are reserved for future use and deactivated. 
 - ports 12-48 are configured for VLAN 100 and used to connect printers to the prusa-connect server

## __server__
 - running (Proxmox)[www.proxmox.com]
 - hosts virtual machines to serve the system's software.
 - configured to recive multiple vlans from the __switch__
 - virtual machine 200 hosts prusa-connect
 - virtual machine 209 hosts the __kiosk__ webui

## __kiosk__
 - runs some form of linux
 - 
