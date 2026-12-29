"""Preview a sample locally. An explicit --run initiates one billable job."""
import argparse
from decimal import Decimal
import json
import os
from pathlib import Path

ACTORS = {
    "download": "3ZEyFvG4VeibGnPZb",
    "deduplicate": "3QwZF7Gw9gwS4nQcQ",
    "resize": "RyaWPjDEZMIYfBQVk",
    "pdf": "OrPDKhvWsM2vbl8eW",
    "pagespeed": "976rkQxOh0wfliMWk"
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", choices=ACTORS)
    parser.add_argument("--run", action="store_true", help="Start a billable Actor run")
    args = parser.parse_args()
    body = json.loads(Path(__file__).with_name(args.job + ".json").read_text())
    if not args.run:
        print("Offline preview. No request sent.")
        print(json.dumps(body, indent=2))
        return
    from apify_client import ApifyClient
    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run = client.actor(ACTORS[args.job]).call(
        run_input=body, max_total_charge_usd=Decimal("0.01"), restart_on_error=False
    )
    if not run:
        raise SystemExit("No response. Check Console before retrying.")
    print(run["status"], "https://console.apify.com/actors/runs/" + run["id"])


if __name__ == "__main__":
    main()
