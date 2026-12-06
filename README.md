# Giky Quote Planner for Wox

Estimate how many whole media outputs fit a recorded USD quote after
setting aside a reserve for revisions or separate fees. The standalone
script responds to Wox's local JSON-RPC query interface and uses decimal
arithmetic.

Install Wox.Plugin.Script.GikyQuotePlanner.py into the Wox script plugins
directory on Linux with Wox 2.5.1 and Python 3.10 or later.
Search "gq output 12 0.28 2" for a per-output quote
or "gq second 12 0.28 5 2" for a per-second quote. The second example
fits seven five-second outputs at 0.28 USD per second after reserving
2 USD from a 12 USD budget, leaving 0.20 USD unused after the reserve.
The rate is synthetic.

Queries run without credentials, network requests or generation.
The estimate uses your supplied rate, duration and reserve. Consult the
[Giky API documentation](https://gikyapi.com/docs/) for live prices,
model limits and separate provider charges. [Giky API](https://gikyapi.com/)

The plugin does not add estimates to Wox's recent-result restoration.
Each calculation describes a one-time budget decision and may include
a sensitive quote.

The published script runs in its own Python process. It ships no Wox SDK
or other dependency. The early SDK experiment remains in the repository
for reference and is outside the script distribution.
