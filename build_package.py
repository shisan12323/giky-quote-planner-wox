from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from plan import plan_saved_quote, submitted_query


output = Path("wox.plugin.GikyQuotePlanner.wox")
files = ("plugin.json", "__init__.py", "main.py", "plan.py", "Images/quote.png")
with ZipFile(output, "w") as archive:
    for item in files:
        content = Path(item).read_bytes()
        archive.writestr(ZipInfo(item, date_time=(2026, 1, 1, 0, 0, 0)), content, ZIP_DEFLATED)
    for item in files:
        assert archive.read(item) == Path(item).read_bytes()

assert submitted_query("second 12 0.28 5 2") == {
    "complete_outputs": 7, "unit_cost_usd": "1.4", "unused_after_reserve_usd": "0.2", "reserve_usd": "2",
}
assert submitted_query("output 12 0.28 2")["complete_outputs"] == 35
assert plan_saved_quote("output", "2", "1", "2")["complete_outputs"] == 0
try:
    plan_saved_quote("output", "1", "0")
except ValueError:
    pass
else:
    raise AssertionError("Zero rate must be rejected")
Path("package.sha256").write_bytes(f"{sha256(output.read_bytes()).hexdigest()}  {output.name}\n".encode("ascii"))
