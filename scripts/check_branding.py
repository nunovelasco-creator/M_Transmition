#!/usr/bin/env python3
import json, subprocess, struct
from pathlib import Path
app=Path("apps/zf8hp")
s=json.loads((app/"app.json").read_text())
assert s["id"]=="zf8hp" and s["title"]=="M_Transmition"
assert s["screens"][0]["title"]==s["texts"]["zh-CN"]["title"]=="M_Transmition"
assert subprocess.check_output(["git","hash-object",str(app/"icon.png")],text=True).strip()=="8db7d6c0bdfb3b4671208b86a8e448aa2dfd720e"
assert s['config']['readOnly'] is True
b=(app/"icon.png").read_bytes()
assert b.startswith(bytes.fromhex("89504e470d0a1a0a")) and struct.unpack(">II",b[16:24])==(352,352)
