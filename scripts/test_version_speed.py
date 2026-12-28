"""Benchmark historical RVE-2.x tags with the TensorRT backend.

Usage:
    python scripts/test_version_speed.py [--backend-python PATH] [--repo URL]

The script clones the fork into ``real-video-enhancer`` (if missing), downloads
the test video/model into that checkout, then checks out each ``RVE-2*`` tag in
ascending version order before benchmarking it.
"""

import argparse
import os
import re
import subprocess
import sys

import requests


FORK_REPO = "https://github.com/LacklusterOpsec/Lackluster-Video-Enhancer.git"
TEST_VIDEO_URL = "https://v.animethemes.moe/JujutsuKaisenS2-OP1-NCBD1080.webm"
MODEL_URL = "https://github.com/TNTwise/real-video-enhancer-models/releases/download/models/rife4.6.pkl"


def download_file(url, destination):
    if os.path.exists(destination):
        print(f"{destination} already exists, skipping download.")
        return
    response = requests.get(url, stream=True, timeout=60)
    response.raise_for_status()
    with open(destination, "wb") as file:
        for data in response.iter_content(1024):
            file.write(data)
    print(f"Downloaded {destination} from {url}")


def get_git_tags():
    result = subprocess.run(
        ["git", "tag", "--list", "RVE-2*"],
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    )
    return result.stdout.splitlines()


def version_key(tag):
    return tuple(int(part) for part in re.findall(r"\d+", tag))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=FORK_REPO, help="Repository URL to clone")
    parser.add_argument(
        "--backend-python",
        default=sys.executable,
        help="Python interpreter with backend dependencies (torch/TensorRT)",
    )
    args = parser.parse_args()

    clone_dir = "real-video-enhancer"
    if not os.path.isdir(clone_dir):
        subprocess.run(["git", "clone", args.repo, clone_dir], check=True)
    os.chdir(clone_dir)

    download_file(TEST_VIDEO_URL, "test_video.webm")
    download_file(MODEL_URL, "rife4.6.pkl")

    tags = sorted(get_git_tags(), key=version_key)
    print("Found tags:", tags)
    for tag in tags:
        print(f"\n=== Benchmarking {tag} ===")
        subprocess.run(["git", "checkout", tag], check=True)
        subprocess.run(
            [
                args.backend_python,
                "backend/rve-backend.py",
                "-i",
                "test_video.webm",
                "--benchmark",
                "--interpolate_model",
                "rife4.6.pkl",
                "--interpolate_factor",
                "2",
                "-b",
                "tensorrt",
            ],
            check=False,
        )


if __name__ == "__main__":
    main()
