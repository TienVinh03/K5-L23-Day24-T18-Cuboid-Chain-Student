"""Lập kế hoạch QC5 từ bộ K2 vòng 2. Chạy bằng python -m scripts.qc_sample."""

import argparse
from collections import Counter
import csv
from dataclasses import dataclass
import json
import math
from pathlib import Path
import random
import re
import sys

from labkit.__main__ import SNAPSHOT_FIELDS, load_schedule, read_csv


LARGE_VEHICLES = {"Truck", "Bus"}
LABELS = {"Car", "Cyclist", "Pedestrian"} | LARGE_VEHICLES
MIN_TOTAL = 60
MIN_PART = 10
MIN_TRAP = 6


@dataclass(frozen=True, order=True)
class Cuboid:
    lat: str
    frame: str
    box_id: str
    label: str
    distance: float


def read_cuboids(path, part, frames):
    seen = set()
    boxes = []
    for row in read_csv(path, SNAPSHOT_FIELDS):
        frame, box_id, label = row["frame"], row["id"], row["class"]
        key = frame, box_id
        if frame not in frames or not re.fullmatch(r"0|[1-9][0-9]*", box_id):
            raise ValueError(f"frame hoặc box ID không hợp lệ: {frame}/{box_id}")
        if key in seen:
            raise ValueError(f"trùng cuboid {frame}/{box_id}")
        seen.add(key)
        if label not in LABELS or row["occluded"] not in {"0", "1"}:
            raise ValueError(f"class hoặc occluded không hợp lệ cho {frame}/{box_id}")
        try:
            x, y, z, length, width, height, yaw = (
                float(row[name]) for name in ("x", "y", "z", "l", "w", "h", "yaw")
            )
        except ValueError as exc:
            raise ValueError(f"tọa độ hoặc kích thước không hợp lệ cho {frame}/{box_id}") from exc
        if not all(map(math.isfinite, (x, y, z, length, width, height, yaw))) or min(length, width, height) <= 0:
            raise ValueError(f"tọa độ hoặc kích thước không hợp lệ cho {frame}/{box_id}")
        distance = math.hypot(x, y)
        if distance <= 50:
            boxes.append(Cuboid(part, frame, box_id, label, distance))
    return boxes


def plan_sample(schedule, snapshots, trap_frames, seed):
    frames_by_part = {part: row["frames"].split() for part, row in sorted(schedule.items())}
    outside = trap_frames.difference(frame for frames in frames_by_part.values() for frame in frames)
    if outside:
        raise ValueError(f"Frame khó nằm ngoài lịch: {', '.join(sorted(outside))}")

    available_by_part = {}
    sources = {}
    problems = []
    for part, frames in frames_by_part.items():
        path = snapshots / f"r2_{part}_K2.csv"
        try:
            available_by_part[part] = read_cuboids(path, part, frames)
            sources[part] = str(path)
        except FileNotFoundError:
            sources[part] = None
            problems.append(f"{part}: thiếu {path.name}")
        except (OSError, ValueError, csv.Error) as exc:
            raise ValueError(f"{path}: {exc}") from exc

    rng = random.Random(seed)
    pool = sorted(box for boxes in available_by_part.values() for box in boxes)
    rng.shuffle(pool)
    selected = set()

    def take(group, minimum):
        needed = minimum - sum(box in selected for box in group)
        if needed > 0:
            selected.update([box for box in group if box not in selected][:needed])

    trap_pool = [box for box in pool if box.frame in trap_frames]
    large_pool = [box for box in pool if box.label in LARGE_VEHICLES]
    far_pool = [box for box in pool if box.distance > 30]
    take(trap_pool, MIN_TRAP)
    take(large_pool, 1)
    take(far_pool, 1)
    for part in available_by_part:
        take([box for box in pool if box.lat == part], MIN_PART)
    take(pool, MIN_TOTAL)

    scans = []
    selected_by_part = Counter(box.lat for box in selected)
    for part, boxes in available_by_part.items():
        count = selected_by_part[part]
        if count < MIN_PART:
            problems.append(f"{part}: chỉ có {count}/{MIN_PART} cuboid trong 50 m")
        counts_by_frame = Counter(box.frame for box in boxes)
        frames = sorted(frames_by_part[part])
        rng.shuffle(frames)
        frame = min(frames, key=counts_by_frame.__getitem__)
        scans.append({"lat": part, "frame": frame, "in_range_boxes": counts_by_frame[frame],
                      "status": "unverified"})

    trap_count = sum(box.frame in trap_frames for box in selected)
    if trap_count < MIN_TRAP:
        problems.append(f"Frame khó do Coach chỉ định: {trap_count}/{MIN_TRAP} cuboid")
    if len(selected) < MIN_TOTAL:
        problems.append(f"Toàn lô: có {len(selected)}/{MIN_TOTAL} cuboid trong mẫu")

    return {
        "status": "incomplete" if problems else "ready_for_review",
        "seed": seed,
        "coach_trap_frames": sorted(trap_frames),
        "snapshots": sources,
        "problems": problems,
        "counts": {
            "available": len(pool),
            "selected": len(selected),
            "available_by_part": {part: len(available_by_part[part]) if part in available_by_part else None
                                  for part in frames_by_part},
            "selected_by_part": {part: selected_by_part[part] for part in frames_by_part},
            "trap": {"available": len(trap_pool), "selected": trap_count},
            "truck_or_bus": {"available": len(large_pool), "selected": sum(box in selected for box in large_pool)},
            "over_30_m": {"available": len(far_pool), "selected": sum(box in selected for box in far_pool)},
        },
        "cuboids": [
            {"lat": box.lat, "frame": box.frame, "box_id": box.box_id, "class": box.label,
             "dist_m": box.distance, "coach_trap": box.frame in trap_frames, "status": "unverified"}
            for box in sorted(selected)
        ],
        "frame_scans": scans,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schedule", type=Path, required=True, help="Lịch schedule_r2.csv")
    parser.add_argument("--snapshots", type=Path, required=True, help="Thư mục chứa r2_L<n>_K2.csv")
    trap = parser.add_mutually_exclusive_group(required=True)
    trap.add_argument("--trap-frames", type=Path, help="Danh sách frame khó do Coach cấp, một mã mỗi dòng")
    trap.add_argument("--no-trap-frames", action="store_true", help="Chưa có danh sách, báo thiếu hạn ngạch frame khó")
    parser.add_argument("--seed", required=True, help="Chuỗi seed ghi lại trong kế hoạch")
    parser.add_argument("--out", type=Path, required=True, help="Tệp JSON kế hoạch mới, ví dụ local/qc5-plan.json")
    args = parser.parse_args()
    if not args.seed.strip():
        parser.error("Seed không được để trống")

    try:
        traps = args.trap_frames.read_text(encoding="utf-8-sig").split() if args.trap_frames else []
        if len(set(traps)) != len(traps):
            raise ValueError("Danh sách frame khó có mã trùng")
        plan = plan_sample(load_schedule(args.schedule), args.snapshots, set(traps), args.seed)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8", newline="\n") as handle:
            json.dump(plan, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))

    print(f"{plan['status']}: {args.out}")
    for problem in plan["problems"]:
        print(problem, file=sys.stderr)
    return int(bool(plan["problems"]))


if __name__ == "__main__":
    raise SystemExit(main())
