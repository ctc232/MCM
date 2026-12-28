#!/usr/bin/env python3
"""Verify pinned GitHub sources or clone them into an ignored cache directory."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "sources.lock.json"
CACHE = ROOT / ".cache" / "github-sources"


def run_git(arguments: list[str], *, cwd: Path | None = None) -> str:
    process = subprocess.run(
        ["git", *arguments],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )
    if process.returncode != 0:
        raise RuntimeError(process.stderr.strip() or process.stdout.strip())
    return process.stdout.strip()


def verify_source(source: dict[str, str]) -> None:
    repository = source["repository"] + ".git"
    tag = source["tag"]
    output = run_git(
        ["ls-remote", "--tags", repository, f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}"]
    )
    hashes = {line.split()[0] for line in output.splitlines() if line.strip()}
    if source["commit"] not in hashes:
        raise RuntimeError(
            f"{source['package']} 标签 {tag} 未解析到锁定提交 {source['commit']}"
        )
    print(f"OK  {source['package']:<14} {tag:<18} {source['commit'][:12]}")


def clone_source(source: dict[str, str], *, force: bool) -> None:
    target = CACHE / source["package"]
    if target.exists():
        if not force:
            print(f"SKIP {source['package']}：{target} 已存在，使用 --force 可重建")
            return
        _safe_remove_cache_target(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    run_git(
        [
            "clone",
            "--filter=blob:none",
            "--depth",
            "1",
            "--branch",
            source["tag"],
            source["repository"],
            str(target),
        ]
    )
    actual = run_git(["rev-parse", "HEAD"], cwd=target)
    if actual != source["commit"]:
        raise RuntimeError(
            f"{source['package']} 检出提交 {actual}，与锁定值 {source['commit']} 不一致"
        )
    print(f"CLONED {source['package']} -> {target}")


def _safe_remove_cache_target(target: Path) -> None:
    resolved_target = target.resolve()
    cache_root = CACHE.resolve()
    try:
        resolved_target.relative_to(cache_root)
    except ValueError as error:
        raise RuntimeError(f"拒绝删除缓存目录之外的路径：{resolved_target}") from error
    if resolved_target.is_symlink():
        resolved_target.unlink()
    else:
        shutil.rmtree(resolved_target)


def download_source(source: dict[str, str], *, force: bool) -> None:
    target = CACHE / source["package"]
    if target.exists():
        if not force:
            print(f"SKIP {source['package']}：{target} 已存在，使用 --force 可重建")
            return
        _safe_remove_cache_target(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    url = f"{source['repository']}/archive/{source['commit']}.tar.gz"
    print(f"GET  {url}")
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=f".{source['package']}-") as temp_name:
        temp = Path(temp_name)
        archive_path = temp / "source.tar.gz"
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "MCM-algorithm-course-source-fetch/1.0"},
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                with archive_path.open("wb") as output:
                    shutil.copyfileobj(response, output, length=1024 * 1024)
        except Exception as error:
            raise RuntimeError(
                f"下载 {source['package']} 失败（GitHub 网络可能受限）：{error}"
            ) from error
        extract_dir = temp / "extract"
        extract_dir.mkdir()
        with tarfile.open(archive_path, mode="r:gz") as archive:
            archive.extractall(extract_dir, filter="data")
        children = [item for item in extract_dir.iterdir() if item.is_dir()]
        if len(children) != 1:
            raise RuntimeError(f"{source['package']} 归档解压后未找到唯一根目录")
        shutil.move(str(children[0]), str(target))
    (target / "GITHUB_SOURCE.json").write_text(
        json.dumps(
            {
                "package": source["package"],
                "version": source["version"],
                "repository": source["repository"],
                "tag": source["tag"],
                "commit": source["commit"],
                "license": source["license"],
                "download_url": url,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"DOWNLOADED {source['package']} -> {target}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "action",
        choices=["verify", "download", "clone"],
        nargs="?",
        default="verify",
        help="verify pins (default), download a GitHub archive, or clone Git source",
    )
    parser.add_argument("--package", action="append", default=[])
    parser.add_argument("--force", action="store_true")
    arguments = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    selected = manifest["sources"]
    if arguments.package:
        wanted = set(arguments.package)
        selected = [item for item in selected if item["package"] in wanted]
        missing = wanted - {item["package"] for item in selected}
        if missing:
            raise SystemExit(f"未知包：{', '.join(sorted(missing))}")
    try:
        for source in selected:
            if arguments.action == "verify":
                verify_source(source)
            elif arguments.action == "download":
                download_source(source, force=arguments.force)
            else:
                clone_source(source, force=arguments.force)
    except RuntimeError as error:
        print(f"ERROR {error}", file=sys.stderr)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
