from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


root = Path(__file__).resolve().parent
metadata = json.loads((root / "plugin.json").read_text())
metadata.pop("Entry")
metadata["Runtime"] = "script"
metadata["SupportedOS"] = ["Linux"]
icon = "base64:data:image/png;base64," + b64encode((root / "Images/quote.png").read_bytes()).decode("ascii")
metadata["Icon"] = icon
header = "\n".join("# " + line for line in json.dumps(metadata, indent=2).splitlines())
plain_source = (
    "#!/usr/bin/env python3\n" + header + "\n\n"
    + (root / "plan.py").read_text() + "\n\n"
    + "plugin_icon = " + repr(icon) + "\n\n"
    + (root / "script_entry.py").read_text()
)
script = root / "Wox.Plugin.Script.GikyQuotePlanner.py"
if sys.argv[1:] == ["--write"]:
    script.write_text(plain_source, encoding="utf-8")
assert script.read_text(encoding="utf-8") == plain_source
compile(plain_source, str(script), "exec")


def dispatch(query, method="query"):
    request = json.dumps({"jsonrpc": "2.0", "id": 8, "method": method, "params": {"raw_query": query}})
    process = subprocess.run([sys.executable, "-I", str(script)], input=request, capture_output=True,
                             text=True, check=True, timeout=5)
    assert process.stderr == ""
    response = json.loads(process.stdout)
    assert response["jsonrpc"] == "2.0" and response["id"] == 8
    return response


def title(query):
    return dispatch(query)["result"]["items"][0]["title"]


assert title("gq second 12 0.28 5 2").startswith("7 complete outputs")
assert title("gq output 12 0.28 2").startswith("35 complete outputs")
assert title("gq output 2 1 2").startswith("0 complete outputs")
assert title("gq output 2 0") == "Check quote inputs"
assert title("gq") == "Plan from your recorded media quote"
assert dispatch("gq", "action")["error"]["code"] == -32601
digest = sha256(script.read_bytes()).hexdigest()
(root / "package.sha256").write_bytes(f"{digest}  {script.name}\n".encode("ascii"))
print("Six standalone JSON-RPC cases passed; the script imports only the Python standard library.")
