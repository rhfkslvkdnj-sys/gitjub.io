#!/usr/bin/env python3
"""
hwp2pdf.py - HWP 파일을 PDF로 변환하는 도구
LibreOffice를 사용하여 .hwp 파일을 .pdf로 변환합니다.

사용법:
    python3 hwp2pdf.py 파일.hwp
    python3 hwp2pdf.py 파일1.hwp 파일2.hwp -o 출력폴더
    python3 hwp2pdf.py 폴더경로/ --batch
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path


def find_libreoffice():
    """LibreOffice 실행 파일 경로를 찾습니다."""
    candidates = [
        "libreoffice",
        "soffice",
        "/usr/bin/libreoffice",
        "/usr/lib/libreoffice/program/soffice",
        "/opt/libreoffice/program/soffice",
    ]
    for cmd in candidates:
        result = subprocess.run(
            ["which", cmd], capture_output=True, text=True
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
        if os.path.isfile(cmd):
            return cmd
    return None


def convert_hwp_to_pdf(hwp_path: Path, output_dir: Path, libreoffice_bin: str) -> bool:
    """
    HWP 파일 하나를 PDF로 변환합니다.

    Args:
        hwp_path: 변환할 .hwp 파일 경로
        output_dir: PDF를 저장할 폴더
        libreoffice_bin: LibreOffice 실행 파일 경로

    Returns:
        변환 성공 여부
    """
    if not hwp_path.exists():
        print(f"  [오류] 파일을 찾을 수 없습니다: {hwp_path}")
        return False

    if hwp_path.suffix.lower() not in (".hwp", ".hwpx"):
        print(f"  [경고] HWP/HWPX 파일이 아닙니다: {hwp_path}")
        return False

    output_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        libreoffice_bin,
        "--headless",
        "--convert-to", "pdf",
        "--outdir", str(output_dir),
        str(hwp_path),
    ]

    print(f"  변환 중: {hwp_path.name} → {hwp_path.stem}.pdf")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120,
        )

        expected_pdf = output_dir / (hwp_path.stem + ".pdf")

        if result.returncode == 0 and expected_pdf.exists():
            size_kb = expected_pdf.stat().st_size / 1024
            print(f"  [완료] {expected_pdf.name} ({size_kb:.1f} KB)")
            return True
        else:
            print(f"  [오류] 변환 실패: {hwp_path.name}")
            if result.stderr:
                print(f"         {result.stderr.strip()}")
            return False

    except subprocess.TimeoutExpired:
        print(f"  [오류] 시간 초과 (120초): {hwp_path.name}")
        return False
    except Exception as e:
        print(f"  [오류] 예외 발생: {e}")
        return False


def collect_hwp_files(paths: list[str]) -> list[Path]:
    """입력 경로 목록에서 HWP/HWPX 파일을 수집합니다."""
    files = []
    for p in paths:
        path = Path(p)
        if path.is_dir():
            found = list(path.rglob("*.hwp")) + list(path.rglob("*.hwpx"))
            if not found:
                print(f"[경고] '{path}' 폴더에 HWP 파일이 없습니다.")
            files.extend(found)
        elif path.is_file():
            files.append(path)
        else:
            print(f"[경고] '{path}' 를 찾을 수 없습니다.")
    return files


def main():
    parser = argparse.ArgumentParser(
        description="HWP/HWPX 파일을 PDF로 변환합니다.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
예시:
  python3 hwp2pdf.py 문서.hwp
  python3 hwp2pdf.py *.hwp -o pdf출력/
  python3 hwp2pdf.py 문서폴더/ -o 변환결과/
        """,
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        metavar="파일/폴더",
        help="변환할 HWP/HWPX 파일 또는 폴더 경로",
    )
    parser.add_argument(
        "-o", "--output",
        metavar="출력폴더",
        default=None,
        help="PDF를 저장할 폴더 (기본값: 원본 파일과 같은 폴더)",
    )
    parser.add_argument(
        "--libreoffice",
        metavar="경로",
        default=None,
        help="LibreOffice 실행 파일 경로 (자동 탐색이 실패할 경우 사용)",
    )

    args = parser.parse_args()

    # LibreOffice 경로 확인
    lo_bin = args.libreoffice or find_libreoffice()
    if not lo_bin:
        print("[오류] LibreOffice를 찾을 수 없습니다.")
        print("       설치 방법: sudo apt install libreoffice")
        sys.exit(1)

    print(f"LibreOffice: {lo_bin}")

    # 변환할 파일 수집
    hwp_files = collect_hwp_files(args.inputs)
    if not hwp_files:
        print("[오류] 변환할 HWP 파일이 없습니다.")
        sys.exit(1)

    total = len(hwp_files)
    print(f"\n총 {total}개 파일 변환을 시작합니다.\n")

    success_count = 0
    fail_count = 0

    for i, hwp_file in enumerate(hwp_files, 1):
        print(f"[{i}/{total}]")

        # 출력 폴더 결정
        if args.output:
            out_dir = Path(args.output)
        else:
            out_dir = hwp_file.parent

        ok = convert_hwp_to_pdf(hwp_file, out_dir, lo_bin)
        if ok:
            success_count += 1
        else:
            fail_count += 1

    print(f"\n{'='*40}")
    print(f"변환 완료: 성공 {success_count}개 / 실패 {fail_count}개 / 전체 {total}개")

    if fail_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
