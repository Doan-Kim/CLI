# Image CLI - DOS 스타일 이미지 해석 프로그램

이미지 분석, 변환, 파일 관리를 위한 강력한 CLI 도구입니다.

## 🚀 설치

```bash
# 기본 패키지 설치
pip install click Pillow opencv-python numpy

# OCR 기능 (선택 사항)
pip install pytesseract easyocr

# AI 기능 (선택 사항)
pip install torch torchvision
```

## 📖 사용법

### 기본 구조
```bash
python main.py <명령어그룹> <명령어> [옵션]
```

### 명령어 그룹

#### 1️⃣ **analyze** - 이미지 분석
이미지를 분석하여 정보를 추출합니다.

```bash
# OCR (텍스트 추출)
python main.py analyze ocr image.jpg
python main.py analyze ocr document.png --lang kor+eng --output result.txt

# 객체 탐지
python main.py analyze detect photo.jpg
python main.py analyze detect street.jpg --threshold 0.7

# 색상 분석
python main.py analyze colors landscape.jpg --top 5

# 이미지 정보
python main.py analyze info photo.jpg
```

#### 2️⃣ **transform** - 이미지 변환
이미지를 다양한 방식으로 변환합니다.

```bash
# 크기 조정
python main.py transform resize input.jpg output.jpg --width 800
python main.py transform resize input.jpg output.jpg --scale 0.5
python main.py transform resize input.jpg output.jpg --width 1920 --height 1080

# 회전
python main.py transform rotate image.jpg rotated.jpg --angle 90
python main.py transform rotate image.jpg rotated.jpg --angle 45 --expand

# 자르기
python main.py transform crop image.jpg cropped.jpg --left 100 --top 100 --right 500 --bottom 400

# 필터 적용
python main.py transform filter image.jpg filtered.jpg --filter blur
python main.py transform filter image.jpg filtered.jpg --filter sharpen --intensity 1.5
python main.py transform filter image.jpg filtered.jpg --filter grayscale

# 뒤집기
python main.py transform flip image.jpg flipped.jpg --direction horizontal
python main.py transform flip image.jpg flipped.jpg --direction vertical
```

#### 3️⃣ **io** - 파일 입출력
파일 관리 및 포맷 변환을 수행합니다.

```bash
# 포맷 변환
python main.py io convert image.png jpg
python main.py io convert photo.jpg webp --quality 90
python main.py io convert picture.bmp png --output converted.png

# 파일 목록
python main.py io list ./images
python main.py io list ./images --format jpg --format png
python main.py io list ./images --recursive --min-size 100 --max-size 5000

# 일괄 변환
python main.py io batch-convert ./input ./output --format webp --quality 85
python main.py io batch-convert ./photos ./converted --format jpg

# 파일 이동/복사
python main.py io relocate source.jpg dest.jpg
python main.py io relocate source.jpg dest.jpg --move
```

### 기타 명령어

```bash
# 도움말
python main.py --help
python main.py analyze --help
python main.py transform resize --help

# 버전 정보
python main.py --version

# 로고 표시
python main.py logo

# 프로그램 정보
python main.py info
```

## 📁 프로젝트 구조

```
CLI/
├── main.py                  # 메인 엔트리 포인트
├── pyproject.toml          # 프로젝트 설정
└── commands/               # 명령어 모듈
    ├── __init__.py
    ├── Image/              # 이미지 관련 명령어
    │   ├── analysis.py     # 분석 명령어
    │   └── transform.py    # 변환 명령어
    └── IO/                 # 파일 입출력 명령어
        ├── __init__.py
        └── file_ops.py     # 파일 작업 명령어
```

## 🎨 주요 기능

### 이미지 분석
- ✅ OCR (광학 문자 인식)
- ✅ 객체 탐지
- ✅ 색상 분석
- ✅ 메타데이터 추출

### 이미지 변환
- ✅ 크기 조정 (비율 유지/고정 크기)
- ✅ 회전 (임의 각도)
- ✅ 자르기
- ✅ 필터 (블러, 샤프, 엣지, 그레이스케일 등)
- ✅ 뒤집기 (수평/수직)

### 파일 관리
- ✅ 포맷 변환 (JPG, PNG, BMP, GIF, WebP, TIFF)
- ✅ 일괄 처리
- ✅ 파일 검색 및 목록
- ✅ 파일 이동/복사

## 💡 예제

### 시나리오 1: 문서 스캔 처리
```bash
# 1. 이미지 회전
python main.py transform rotate scan.jpg straight.jpg --angle -2

# 2. 크기 조정
python main.py transform resize straight.jpg resized.jpg --width 1200

# 3. 텍스트 추출
python main.py analyze ocr resized.jpg --output text.txt
```

### 시나리오 2: 웹용 이미지 일괄 최적화
```bash
# 모든 이미지를 WebP로 변환하여 용량 절감
python main.py io batch-convert ./photos ./optimized --format webp --quality 80
```

### 시나리오 3: 썸네일 생성
```bash
# 이미지를 작은 크기로 조정
python main.py transform resize original.jpg thumb.jpg --scale 0.2
```

## 🔧 확장 가능성

이 CLI 도구는 모듈화된 구조로 설계되어 새로운 기능을 쉽게 추가할 수 있습니다:

1. `commands/` 디렉토리에 새 모듈 추가
2. `@click.group()` 또는 `@click.command()` 데코레이터 사용
3. `main.py`에 새 명령어 그룹 등록

## 📝 라이선스

MIT License
