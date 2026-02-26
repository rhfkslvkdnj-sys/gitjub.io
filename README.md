# HWP → PDF 변환기

HWP/HWPX 파일을 PDF로 변환하는 도구입니다. LibreOffice를 백엔드로 사용합니다.

## 필요 조건

- Python 3.8 이상
- LibreOffice

### LibreOffice 설치

**Ubuntu / Debian:**
```bash
sudo apt install libreoffice
```

**macOS (Homebrew):**
```bash
brew install --cask libreoffice
```

**Windows:**
[LibreOffice 공식 사이트](https://www.libreoffice.org/download/download-libreoffice/)에서 다운로드

---

## 사용법

### Python 스크립트 직접 실행

```bash
# 단일 파일 변환
python3 hwp2pdf.py 문서.hwp

# 여러 파일 한번에 변환
python3 hwp2pdf.py 파일1.hwp 파일2.hwp 파일3.hwp

# 폴더 안의 모든 HWP 파일 변환
python3 hwp2pdf.py 문서폴더/

# 출력 폴더 지정
python3 hwp2pdf.py *.hwp -o pdf_결과/

# LibreOffice 경로 직접 지정 (자동 탐색 실패 시)
python3 hwp2pdf.py 문서.hwp --libreoffice /opt/libreoffice/program/soffice
```

### 셸 스크립트 사용 (Linux/macOS)

```bash
# 실행 권한 부여 (최초 1회)
chmod +x hwp2pdf.sh

# 단일 파일 변환
./hwp2pdf.sh 문서.hwp

# 여러 파일 변환
./hwp2pdf.sh *.hwp -o 변환결과/
```

---

## 옵션

| 옵션 | 설명 |
|------|------|
| `-o 폴더` / `--output 폴더` | PDF 저장 폴더 지정 (기본: 원본 파일과 같은 위치) |
| `--libreoffice 경로` | LibreOffice 실행 파일 경로 수동 지정 |

---

## 예시

```
$ python3 hwp2pdf.py 보고서.hwp 계획서.hwp -o pdf출력/

LibreOffice: /usr/bin/libreoffice

총 2개 파일 변환을 시작합니다.

[1/2]
  변환 중: 보고서.hwp → 보고서.pdf
  [완료] 보고서.pdf (245.3 KB)
[2/2]
  변환 중: 계획서.hwp → 계획서.pdf
  [완료] 계획서.pdf (183.7 KB)

========================================
변환 완료: 성공 2개 / 실패 0개 / 전체 2개
```

---

## 지원 형식

| 입력 | 출력 |
|------|------|
| `.hwp` (한글 97~2022) | `.pdf` |
| `.hwpx` (한글 XML 형식) | `.pdf` |

---

## 문제 해결

**변환 후 글꼴이 깨지는 경우**

한글 폰트가 없어서 발생할 수 있습니다. 나눔폰트 등을 설치하세요.

```bash
sudo apt install fonts-nanum fonts-nanum-extra
```

**LibreOffice를 찾을 수 없다는 오류**

`--libreoffice` 옵션으로 경로를 직접 지정하세요.

```bash
python3 hwp2pdf.py 문서.hwp --libreoffice /usr/lib/libreoffice/program/soffice
```
