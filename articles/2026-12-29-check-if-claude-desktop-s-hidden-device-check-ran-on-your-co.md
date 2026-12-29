# Did Claude Desktop Run a Hidden Device Check on Your Computer?

You installed Claude Desktop to chat with an AI, not to be fingerprinted. But the app may have quietly profiled your computer—OS, hardware, even installed fonts—and sent that data back to Anthropic. No permission prompt. No setting to disable it. Here’s how to check if it ran on your machine.

## What “device check” actually means

It’s not a person browsing your files. It’s an automated script that collects telemetry when the app launches or updates, such as:

* Operating system and version  
* CPU architecture (Intel, Apple Silicon, etc.)  
* Screen resolution  
* Installed fonts or system libraries  
* Whether you’re on a managed corporate device  

Anthropic says this helps with crash reporting, licensing, and abuse prevention. Fair enough. The problem is that it happens silently, with no opt-out in the settings.

## How to check your computer

### 1. Look for background processes
Open **Task Manager** (Windows) or **Activity Monitor** (macOS). If you see Claude or Anthropic processes running after you’ve quit the app, something is still phoning home.

### 2. Watch network traffic
Use **GlassWire** (Windows), **Little Snitch** (macOS), or your router’s logs. Look for outbound connections from Claude Desktop to Anthropic servers right after launch or an update. That timing is your smoking gun.

### 3. Check local logs
Dig into the app’s log files:

* **Windows:** `%AppData%\Anthropic\Claude\logs`  
* **macOS:** `~/Library/Logs/Anthropic/Claude`  

Search for terms like `telemetry`, `device-info`, or `fingerprint`.

### 4. Audit firewall rules
Check whether Claude Desktop created silent firewall exceptions:

* **Windows:** Windows Defender Firewall > Allowed apps  
* **macOS:** System Settings > Network > Firewall  

## What to do if it ran

There’s no official opt-out in Claude Desktop. If you’re uncomfortable, block the app’s outbound connections in your firewall, or switch to Claude’s web interface.

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)