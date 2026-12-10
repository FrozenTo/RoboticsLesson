# Lab 4 Safety Agreement — Remote Workflows, Operator Lock & Read-Only MCP Door (`docs/safety_agreement.md`)

Extends the Lab 3 WireGuard direct-control safety agreement ([`../../lab3/docs/safety_agreement.md`](../../lab3/docs/safety_agreement.md)) for **automated workflow playback, multi-user operator locking, shared MQTT/DB telemetry, and the read-only MCP door**.

## 1. Who May Run Workflows Remotely & Pre-Run Checklist
- **Authorized operators:** Only team members registered on `Narva-VPN3` (`10.66.66.2` ASUS RT-BE58U, `10.66.66.3` phone, `10.66.66.4` station PC) who hold the active **Operator Lock** on the station web UI.
- **Mandatory in-room operator:** No workflow may ever be started (locally or remotely) unless a team member is **physically in the room** within reach of the MG400 hardware **E-stop**. When nobody is in the room, the MG400 must be **powered OFF**.
- **Pre-run checklist before clicking Play:**
  1. Confirm with the in-room operator that the table is clear of hands and loose tools.
  2. Verify both the **overhead table camera** and **tool camera** feeds are live (no table camera = no motion).
  3. Verify the workflow passes automated pre-flight checks (all poses within MG400 reach; all `dispense` and `cure` durations within Data Acquisition safety bounds).
  4. Run any new or modified workflow at **20 % speed** on its first execution.

## 2. Operator Lock (Safety Control)
- Only **one** browser/operator may hold control at a time ("Take control"). All other open sessions see who holds the lock and remain strictly read-only.
- The lock releases automatically when the holder clicks **Release** or exceeds the configured idle timeout.
- Never bypass the lock or run a second script sending commands to MG400 simultaneously (single-controller rule from Lab 1).

## 3. UV LED (405 nm) & Solenoid Valve Rules
- **UV LED is never triggered remotely without in-room protection.** Any workflow containing a `cure` step may only be started when an in-room operator wearing **405 nm UV safety glasses** confirms the light shield is in place.
- AtomS3R enforces hardware-timer (`esp_timer`) auto-shutoff and hard upper limits independently of the browser, station PC, or WiFi.

## 4. Network, Database & Secret Hygiene
- MQTT broker, database, and MCP door listen **only** inside the WireGuard VPN (`10.66.66.0/24`). The public Lab 2 Post Office (`https://narva3.roboarena.org`) cannot write to the database or trigger robot/valve/UV actions.
- Passwords, WireGuard private keys, MQTT/DB credentials, and MCP secret links are **never** committed to git or shared in public chats.

## 5. Read-Only MCP Door (Lab 4)
- In Lab 4, the MCP door is **strictly read-only** (`guide`, `status`, `look`, allowlisted `api`) and cannot move the robot or actuate outputs.
- The door is **closed by default**, opened explicitly by the operator with a rotating secret link, auto-closes on idle, and logs every call (timestamp, tool, arguments).
- If a secret link leaks, generate a new link immediately to invalidate the old one.
- Because `look(camera)` exposes the live camera view to the agent, keep private notes, passwords, and unrelated items out of camera view whenever the door is open.
