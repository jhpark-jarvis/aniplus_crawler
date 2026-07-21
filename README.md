# aniplus_crawler

애니플러스 상품 정보를 수집하는 크롤러 묶음입니다.

> 해당 레포지토리는 1회성 데이터 수집을 위해 작성된 코드입니다.
> 데이터셋 구축을 위한 1회성 크롤러이므로, 현재 시점에서는 실제 동작하지 않을 수 있습니다.

## 구성

- `aniplus_original_goods_crawler.py`
  - 일반 상품(`original`) 크롤러
  - 전시 코드별로 상품 목록, 상세 설명, 상세 이미지, 썸네일을 수집합니다.
- `aniplus_reserve_goods_crawler.py`
  - 예약 상품(`reserve`) 크롤러
  - 예약 상품 목록을 수집하고 가공합니다.
- `core.py`
  - 응답 파싱, 데이터프레임 변환, 이미지 저장 로직을 담당합니다.
- `config.py`
  - 저장 경로와 코드 목록을 관리합니다.
- `requirements.txt`
  - 이 프로젝트의 설치 의존성 목록입니다.
- `run.bat`
  - 원본/예약 크롤러를 순서대로 실행하는 Windows용 런처입니다.

## 실행 전제

- Python 3.x
- `selenium`
- `seleniumwire`
- `pandas`
- `requests`
- 브라우저 드라이버가 동작 가능한 환경

## 실행 방법

프로젝트 폴더로 이동한 뒤 실행합니다.

```bash
cd .\aniplus_crawler
python aniplus_original_goods_crawler.py
python aniplus_reserve_goods_crawler.py
```

Windows에서는 `run.bat`로 한 번에 실행할 수 있습니다.

## 주의사항

- 두 스크립트 모두 `D:/data/` 경로에 파일을 저장합니다.
- 저장 경로가 없다면 먼저 생성해야 합니다.
- 사이트 구조가 바뀌면 XPath 또는 응답 조건을 수정해야 할 수 있습니다.

## 독립성 기준

이 폴더는 애니플러스 크롤러만 포함합니다.
다른 프로젝트와 공통으로 쓰는 모듈은 두지 않고, 이 프로젝트만으로 실행 가능한 단위로 구성했습니다.

## 흐름

`config.py` -> `core.py` -> `original_runner.py` / `reserve_runner.py` -> 실행 파일
