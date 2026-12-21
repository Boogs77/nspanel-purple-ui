"""Makes the panel download its .tft (action upload_tft) and follows the log until it ends.
Usage: python upload_tft.py HOST SECRETS_YAML [LOG_FILE]   (needs aioesphomeapi)

Disable the panel in Home Assistant (ESPHome integration) before running, enable it again after."""
import asyncio
import re
import sys

import aioesphomeapi

host, secrets_file = sys.argv[1], sys.argv[2]
log_file = sys.argv[3] if len(sys.argv) > 3 else "upload.log"
key = re.search(r'^api_key:\s*"?([^"\s]+)"?', open(secrets_file, encoding="utf-8").read(), re.M).group(1)
ANSI = re.compile(r"\x1b\[[0-9;]*m")


async def main():
    client = aioesphomeapi.APIClient(host, 6053, None, noise_psk=key)
    done = asyncio.Event()
    result = ["timeout"]
    log = open(log_file, "w", encoding="utf-8")
    last = [-10.0]

    async def stopped(expected):
        if not done.is_set():
            result[0] = "connection lost"
            done.set()

    def on_log(message):
        line = message.message
        if isinstance(line, bytes):
            line = line.decode("utf-8", "replace")
        line = ANSI.sub("", line)
        log.write(line + "\n")
        log.flush()
        if "nextion" not in line:
            return
        progress = re.search(r"Upload: ([0-9.]+)%", line)
        if progress:
            if float(progress.group(1)) - last[0] >= 10:
                last[0] = float(progress.group(1))
                print(line, flush=True)
            return
        print(line, flush=True)
        if "Upload successful" in line:
            result[0] = "SUCCESS"
            done.set()
        elif re.search(r"Upload failed|TFT upload error|Upload prep failed", line):
            result[0] = "FAILED"
            done.set()

    await client.connect(on_stop=stopped, login=True)
    _, services = await client.list_entities_services()
    service = next(s for s in services if s.name == "upload_tft")
    client.subscribe_logs(on_log, log_level=aioesphomeapi.LogLevel.LOG_LEVEL_DEBUG)
    await asyncio.sleep(2)
    await client.execute_service(service, {})
    try:
        await asyncio.wait_for(done.wait(), 2400)
    except asyncio.TimeoutError:
        pass
    await asyncio.sleep(3)
    print("RESULT:", result[0])


asyncio.run(main())
