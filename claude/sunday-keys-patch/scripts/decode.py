"""decode.py in.rtp out.wav : iPad audio capture (pymobiledevice3 start-audio-stream) -> 48 kHz stereo WAV, gaps kept as silence"""
import struct, sys, wave
from pymobiledevice3.remote.core_device.aac_eld import AACELDDecoder
from pymobiledevice3.remote.core_device.rtp import rtp_payload
b, i, pk = open(sys.argv[1], "rb").read(), 0, []
while i + 4 <= len(b):
    n = int.from_bytes(b[i:i+4], "big"); pk.append(b[i+4:i+4+n]); i += 4 + n
hdr = lambda p: struct.unpack(">HI", p[2:8])
pk = [p for p in pk if p[1] & 127 == 101]
s0, t0 = hdr(pk[0])
pk.sort(key=lambda p: (hdr(p)[1] - t0) & 0xFFFFFFFF)
dec, out, bad = AACELDDecoder(), bytearray(), 0
for p in pk:
    pos = ((hdr(p)[1] - t0) & 0xFFFFFFFF) * 4
    if pos > len(out) + 1920: out.extend(bytes(pos - len(out)))
    try: out.extend(dec.decode(rtp_payload(p)))
    except Exception: bad += 1
lost = ((hdr(pk[-1])[0] - s0) & 0xFFFF) + 1 - len(pk)
with wave.open(sys.argv[2], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(bytes(out))
print(f"{len(pk)} packets, {lost} lost, {bad} undecodable, {len(out)/192000:.2f} s of audio")
