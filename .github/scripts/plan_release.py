"""Select Playwright versions for a tagged Plus revision."""
import json
import re
import sys
from datetime import datetime

STABLE_VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def plan(published_at, tagged_at, event="schedule"):
    cutoff = parse_time(tagged_at)
    releases = sorted(
        (parse_time(value), tuple(map(int, version.split("."))), version)
        for version, value in published_at.items()
        if STABLE_VERSION.fullmatch(version)
    )
    baseline = max(
        (release for release in releases if release[0] <= cutoff),
        key=lambda release: release[1],
        default=None,
    )
    if baseline is None:
        raise ValueError("No stable Playwright version existed at the Plus tag timestamp")

    selected = [baseline[2]]
    if event == "push":
        return selected

    # An upstream backport must not make an older release eligible again.
    highest = baseline[1]
    for published, version_tuple, version in releases:
        if published > cutoff and version_tuple > highest:
            selected.append(version)
            highest = version_tuple
    return selected


if __name__ == "__main__":
    tagged_at, event = sys.argv[1:]
    print(json.dumps({"version": plan(json.load(sys.stdin), tagged_at, event)}))
