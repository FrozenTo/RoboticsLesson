# Lab 3 Remote Direct-Control Safety Agreement (`docs/safety_agreement.md`)

Extends the Lab 2 Post Office safety agreement to cover **direct real-time control over WireGuard VPN**. All team members must read and follow these rules before using the VPN shortcut.

## 1. Who May Operate via VPN & Pre-Run Checklist
- **Authorized operators:** Only team members whose personal device public key is registered on `Narva-VPN3` (ASUS RT-BE58U `10.66.66.2`, Daniel's phone `10.66.66.3`, Lab Station PC `10.66.66.4`).
- **Mandatory in-room operator:** No robot motion may ever be triggered over VPN unless a team member is **physically in the lab room** within arm's reach of the hardware **E-stop** button on the MG400 base.
- **Unattended room rule:** When nobody is in the room, the MG400 must be **powered OFF** (not merely software-disabled).
- **Pre-run check before remote control:**
  1. Confirm with the in-room operator that the workspace is clear (no hands or loose tools on the table).
  2. Verify the **overhead table camera** feed is live and up to date.
  3. Run any new sequence/motion at **20 % speed** first.

## 2. Camera as a Safety Requirement
- **No table camera = no motion.** If the overhead table camera stream freezes or drops, remote commanding stops immediately.
- The tool-tip camera alone is **not** sufficient for safety because it cannot see where the arm body is moving.

## 3. Detecting a Robot Base Climb-Out Remotely
- The MG400 sits in a sloped-wall base: if it collides with an obstacle, it climbs out of the base and stops mechanically.
- **How to detect this remotely:**
  1. **Overhead table camera:** The robot base shifts/tilts visibly out of its seated outline on the Gridfinity table.
  2. **MG400 Studio UI (`/api/state`):** Robot enters an alarm/error or disabled state and stops responding to normal idle/ready transitions, and reported pose no longer matches expected grid position.
- **Recovery:** Never attempt to re-enable or re-command remotely; only the in-room operator may power off, physically re-seat the robot in the base, inspect the cause, and re-enable locally.

## 4. Mid-Move Disconnect Rule
- Direct remote control must **never** allow blind motion to continue if the VPN/network drops mid-command.
- If the control link drops during movement, the station must stop motion and bring the robot to a safe state (tested 3× by disabling WireGuard mid-move before live remote demos).

## 5. UV LED (405 nm) Safety
- **Never triggered remotely over VPN.** Only an in-room operator wearing UV eye protection and confirming the light shield/cover is in place may press the Atom test button.
- The **AtomS3R itself** enforces the burn timer and hard maximum duration — the LED always turns off automatically even if the browser closes or WiFi drops.

## 6. VPN Key & Separation Rules
- Private WireGuard keys never leave the device where they were generated and are never committed to git or shared in chat.
- **Lost/stolen phone:** Remove its `[Peer]` block from `/etc/wireguard/wg0.conf` on `Narva-VPN3` and reload `wg-quick@wg0` the **same day**.
- Lab 2 Post Office (`https://narva3.roboarena.org`) and Lab 3 WireGuard (`wg0`) remain strictly separated.

---

## 7. Lab 4 Extension — Remote Workflow Execution, Operator Lock & Read-Only MCP Door (`10.12.2026`)
- **Who may start a workflow remotely:** Only an authorized team member who currently holds the **Operator Lock** ("Take control") on the station UI, and only while an in-room operator is physically present at the MG400 **E-stop**.
- **Pre-play checklist before running any workflow:**
  1. Confirm with the in-room operator that the table is clear and the E-stop is within reach.
  2. Verify the live overhead table camera + tool camera feeds are active.
  3. Confirm the workflow passed automated pre-flight validation (every pose inside MG400 reach limits; every dispense/cure duration within Data Acquisition safety limits).
  4. Play any newly recorded or edited workflow at **20 % speed** on its first run.
- **Operator lock is a safety control:** Only one browser/operator may hold control at a time; all other connected viewers stay read-only. Releasing control ("Release") or exceeding the idle timeout automatically frees the lock.
- **UV LED in workflows:** A workflow containing a `cure` (405 nm UV LED) step may **never** be started remotely unless an in-room operator wearing **405 nm UV safety glasses** confirms the light shield is in place.
- **Database, MQTT & secrets:** MQTT broker and database listen **only** on the WireGuard tunnel (`10.66.66.1`); public Post Office cannot write to the database; no passwords, private keys, or MCP secret links are committed to git or pasted into public chat.
- **Read-only MCP door (Lab 4):** Closed by default, accessible only inside the VPN, auto-closes on idle, logs every call, and **never** moves the robot or triggers outputs in Lab 4. If a secret link leaks, generate a new link immediately (invalidating the old one). Team agrees to keep sensitive items out of camera view whenever the MCP door is open.
