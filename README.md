# M_Transmition

![M_Transmition icon](apps/zf8hp/icon.png)

Independent adaptation of [Transmission Config](https://github.com/cauliflowermossgrape/idrive7-apps/tree/9a04014fa14f5d160dc7649cf026c658d76ae140/apps/zf8hp) for the M_STORE. Original source and MIT license retained. Changes: approved M_Transmition name and icon only; application ID `zf8hp`, settings and read-only diagnostic logic retained. Initial candidate 1.5.22 is based on upstream 1.5.21; package qualification and physical MGU validation are pending.

## Features

Live ZF 8HP EGS data, clutch fill adaptations, shift maps, temperature history and read-only fault memory. Experimental; verified controller variants only by default. G31 compatibility is not established by this import. Test with the car parked.

## Installation

Use [M_STORE](https://github.com/nunovelasco-creator/M_STORE) after a qualified package appears. Do not install the upstream application with the same ID alongside this edition. Required runtime versions are declared in the manifest.

[Original application instructions and limitations](apps/zf8hp/README.md) · [Original license](LICENSE). Upstream updates are checked every 12 hours and require regression and package validation before publication.
