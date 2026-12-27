"""rec_wifi.py out.rtp seconds : record the iPad's own sound over Wi-Fi (no cable). Max ~18 s: the iPad ends longer streams."""
import asyncio, logging, os, sys, time
from pathlib import Path
from pymobiledevice3.lockdown import create_using_mobdev2
from pymobiledevice3.remote.core_device.screen_stream import capture_audio_rtp_to_file
from pymobiledevice3.remote.tunnel_service import CoreDeviceTunnelProxy
from pymobiledevice3.remote.userspace_tunnel import TunnelProvider, UserspaceRsdTunnel
UDID = os.environ.get("SK_UDID") or sys.exit("SK_UDID is not set: put the iPad's id in scripts/local.env (references/setup.md)")
logging.basicConfig(level=logging.INFO, stream=sys.stdout, format="%(asctime)s %(message)s")
async def provider():
    ld = await create_using_mobdev2(udid=UDID)
    # The iPad allows one Wi-Fi heartbeat per computer and the running iphone-control daemon holds it; a second one
    # knocks both off and the stream dies after 10 s. So iphone-control must be running, and we send none.
    async def none(): pass
    ld._ensure_heartbeat = none
    print("connected over Wi-Fi to", getattr(ld, "hostname", "?"), flush=True)
    return TunnelProvider(await CoreDeviceTunnelProxy.create(ld), ld)
async def main():
    t = time.time(); secs = min(float(sys.argv[2]), 18)
    async with UserspaceRsdTunnel(provider_factory=provider) as rsd:
        print(f"tunnel ready after {time.time()-t:.1f}s", flush=True)
        await capture_audio_rtp_to_file(rsd, Path(sys.argv[1]), duration=secs)
asyncio.run(main())
