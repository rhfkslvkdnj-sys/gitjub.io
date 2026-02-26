#!/bin/bash
# hwp2pdf.sh - HWP → PDF 변환 셸 스크립트 래퍼
# 사용법: ./hwp2pdf.sh [파일.hwp ...] [-o 출력폴더]

set -euo pipefail

# 색상 출력
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# python3 확인
if ! command -v python3 &>/dev/null; then
    echo -e "${RED}[오류] python3가 필요합니다.${NC}"
    exit 1
fi

# libreoffice 확인
if ! command -v libreoffice &>/dev/null; then
    echo -e "${RED}[오류] LibreOffice가 필요합니다.${NC}"
    echo "       설치: sudo apt install libreoffice"
    exit 1
fi

if [ $# -eq 0 ]; then
    echo "HWP → PDF 변환기"
    echo ""
    echo "사용법:"
    echo "  $0 파일.hwp"
    echo "  $0 파일1.hwp 파일2.hwp"
    echo "  $0 폴더경로/"
    echo "  $0 *.hwp -o pdf_출력폴더/"
    echo ""
    echo "옵션:"
    echo "  -o 폴더   PDF 저장 폴더 지정"
    exit 0
fi

echo -e "${GREEN}HWP → PDF 변환기${NC}"
echo ""

python3 "${SCRIPT_DIR}/hwp2pdf.py" "$@"
