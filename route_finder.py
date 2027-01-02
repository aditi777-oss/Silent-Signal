import heapq
import webbrowser

from silent_signal import places, straight_distance, SCALE, build_map, ask

# Status of each path, filled in after checking on foot:
#   "yes"     = checked: ramp or level the whole way
#   "no"      = checked: steps or blocked
#   "unknown" = not checked yet
# The links below are SAMPLE connections, not surveyed paths.
LINKS = [
    ("Main gate", "Academic Block 1"),
    ("Academic Block 1", "Academic Block 2"),
    ("Academic Block 2", "Library"),
    ("Library", "Food court"),
    ("Food court", "Anchor mess"),
    ("Anchor mess", "Mayuri mess"),
    ("Mayuri mess", "Garden"),
    ("Garden", "Central hostel office"),
    ("Central hostel office", "Girls' hostel"),
    ("Garden", "Basketball court"),
    ("Basketball court", "Block 2 Wing A"),
    ("Safal mess", "Volleyball court"),
    ("Volleyball court", "Block 4 Wing B"),
    ("Volleyball court", "Block 5 Wing B"),
    ("Anchor mess", "Safal mess"),
]
for n in range(1, 9):
    LINKS.append((f"Block {n} Wing A", f"Block {n} Wing B"))  # via 2nd/5th floor: check lift
for a, b in [(1, 2), (2, 3), (3, 4), (5, 6), (6, 7), (7, 8)]:
    LINKS.append((f"Block {a} Wing B", f"Block {b} Wing A"))

STATUS = {link: "unknown" for link in LINKS}
# Example after checking: STATUS[("Main gate", "Academic Block 1")] = "yes"


def find_route(start, end, allowed):
    """Shortest route (Dijkstra) using only paths with an allowed status."""
    graph = {name: [] for name in places}
    for (a, b), status in STATUS.items():
        if status in allowed:
            d = straight_distance(a, b) * SCALE
            graph[a].append((b, d))
            graph[b].append((a, d))
    queue, seen = [(0, start, [start])], set()
    while queue:
        dist, here, path = heapq.heappop(queue)
        if here == end:
            return dist, path
        if here not in seen:
            seen.add(here)
            for nxt, d in graph[here]:
                heapq.heappush(queue, (dist + d, nxt, path + [nxt]))
    return None


if __name__ == "__main__":
    for number, name in enumerate(places, 1):
        print(number, name)
    start, end = ask("From (number): "), ask("To (number): ")

    result, color = find_route(start, end, {"yes"}), "green"
    if result:
        print("\nChecked step-free route:")
    else:
        result, color = find_route(start, end, {"yes", "unknown"}), "orange"
        print("\nNo checked step-free route. UNVERIFIED draft, do not rely on it:")

    if not result:
        print("No route found.")
    else:
        dist, path = result
        for a, b in zip(path, path[1:]):
            status = STATUS.get((a, b)) or STATUS.get((b, a))
            print(f"  {a} -> {b} [{'checked' if status == 'yes' else 'NOT CHECKED'}]")
        print(f"Estimated distance: {dist / 1000:.2f} km")
        webbrowser.open(build_map("route_map.html", path, color).as_uri())
