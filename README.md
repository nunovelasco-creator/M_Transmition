# M_Transmition

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/zf8hp/icon.png" alt="M_Transmition launcher icon" width="144" />

## Latest project update — 2026-12-18

The original ZF 8HP data and controller protections are retained with the approved M branding. Source 1.5.24 was qualified; central 1.5.25 uses native-size launcher artwork. New shared-infrastructure changes remain subject to review.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_Transmition.png) · [Source history](https://github.com/nunovelasco-creator/M_Transmition/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Transmition/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_Transmition 1.5.25** is present in the central catalog (installation ID `zf8hp`). Available — physical validation pending. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [78842fd4](https://github.com/nunovelasco-creator/M_Transmition/commit/78842fd45cc16f2b620663116571aacecc3d69b0) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_Transmition/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Transmition/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_Transmition/actions)
- **Recorded upstream baseline:** [9a04014f](https://github.com/cauliflowermossgrape/idrive7-apps/commit/9a04014fa14f5d160dc7649cf026c658d76ae140)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;Transmition | 1.5.24 | [Manifest](https://github.com/nunovelasco-creator/M_Transmition/blob/main/apps/zf8hp/app.json) |

### Recent releases

- [v1.5.24](https://github.com/nunovelasco-creator/M_Transmition/releases/tag/v1.5.24) — 2026-12-17
- [v1.5.23](https://github.com/nunovelasco-creator/M_Transmition/releases/tag/v1.5.23) — 2026-12-17
- [v1.5.22](https://github.com/nunovelasco-creator/M_Transmition/releases/tag/v1.5.22) — 2026-12-17
- [Installation catalog](https://github.com/nunovelasco-creator/M_Transmition/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [78842fd4](https://github.com/nunovelasco-creator/M_Transmition/commit/78842fd45cc16f2b620663116571aacecc3d69b0) · 2026-12-18 — docs: mirror original application documentation
- [b63066a5](https://github.com/nunovelasco-creator/M_Transmition/commit/b63066a5790fbf1faeaa1ed7a064a3c7488169b8) · 2026-12-17 — docs: mirror original application documentation
- [395fd0ab](https://github.com/nunovelasco-creator/M_Transmition/commit/395fd0ab8bc171d55abbc4bed8d41b554a03d708) · 2026-12-17 — Qualify approved HD icon as new immutable 1.5.24 package
- [aa45e9f4](https://github.com/nunovelasco-creator/M_Transmition/commit/aa45e9f4d21501eb66b141462909419964388538) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [ad692cc9](https://github.com/nunovelasco-creator/M_Transmition/commit/ad692cc94d24f52f230e9d2a3642b8ef4bfac35f) · 2026-12-17 — Apply approved premium launcher icon &#40;1.5.23&#41;
- [13e0e152](https://github.com/nunovelasco-creator/M_Transmition/commit/13e0e152132c4cf27e93a7bd79e90327fb7d701a) · 2026-12-17 — Fix M&#95;Transmition documentation manifest mapping
- [142a6ff3](https://github.com/nunovelasco-creator/M_Transmition/commit/142a6ff32976a6f25155049a12fafab0ae05c21e) · 2026-12-17 — docs: mirror original application documentation
- [9099ab84](https://github.com/nunovelasco-creator/M_Transmition/commit/9099ab84e24eda14c8f93b7d6b436661f11bae24) · 2026-12-17 — Import pinned Transmission Config 1.5.21 as M&#95;Transmition 1.5.22 with approved branding and qualification workflows

<!-- M-DOCS:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Transmition — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline 9a04014fa14f](https://github.com/cauliflowermossgrape/idrive7-apps/commit/9a04014fa14f5d160dc7649cf026c658d76ae140)

**M-specific changes:** Custom name and approved icon; original layout, read-only logic and functions preserved.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Transmission Config** — Experimental ZF 8HP monitor, read from the gearbox unit (EGS) over the head unit's own diagnostic link, no cable: live oil and electronics temperatures, shaft and engine speeds, gear and converter-clutch state; clutch fill-pressure and fast-fill corrections A–E with their evaluation counters; upshift / downshift / skip maps and cold upshift maps; time spent in each of 23 temperature bands; converter and engagement learning; the EGS fault memory; a browser for all 108 records it reads, and the 8HP applied-element reference. Read-only. Verified on a G22 (SGBD `0F25D0`) and read on a G20 330e's hybrid 8HP; any other EGS stops reading unless *EGS variant* is set to *Try any (unverified)*. Every page carries an EXPERIMENTAL badge. Details in [apps/zf8hp/README.md](apps/zf8hp/README.md).

![Original zf8hp screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/9a04014fa14f5d160dc7649cf026c658d76ae140/docs/screens/zf8hp.png)

![Original zf8hp screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/9a04014fa14f5d160dc7649cf026c658d76ae140/docs/screens/zf8hp_clutches.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Original project manual and full gallery](docs/upstream/PROJECT-README.md)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

Independent adaptation of [Transmission Config](https://github.com/cauliflowermossgrape/idrive7-apps/tree/9a04014fa14f5d160dc7649cf026c658d76ae140/apps/zf8hp) for the M_STORE. Original source and MIT license retained. Changes: approved M_Transmition name and icon only; application ID `zf8hp`, settings and read-only diagnostic logic retained. Initial candidate 1.5.22 is based on upstream 1.5.21; package qualification and physical MGU validation are pending.

## Features

Live ZF 8HP EGS data, clutch fill adaptations, shift maps, temperature history and read-only fault memory. Experimental; verified controller variants only by default. G31 compatibility is not established by this import. Test with the car parked.

## Installation

Use [M_STORE](https://github.com/nunovelasco-creator/M_STORE) after a qualified package appears. Do not install the upstream application with the same ID alongside this edition. Required runtime versions are declared in the manifest.

[Original application instructions and limitations](apps/zf8hp/README.md) · [Original license](LICENSE). Upstream updates are checked every 12 hours and require regression and package validation before publication.
