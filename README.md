markdown# 지원자: 최주희

# 📚 Books to Scrape 크롤링 프로젝트

## 프로젝트 개요
Python Scrapy를 활용하여 Books to Scrape 웹사이트에서 책 정보를 수집하는 크롤링 프로젝트입니다.

## 수집 데이터
- 제목: 책 제목
- 가격: 책 가격 (파운드 단위)
- 별점: 1-5점 (One ~ Five)
- 재고상태: 재고 여부 및 수량
- 이미지: 책 표지 이미지 URL
- 카테고리: 책 카테고리 (Fiction, Poetry, History 등)

## 수집 결과
- 총 수집 책 수: 1,000권
- 출력 형식: JSON, Excel (XLSX)

## 기술 스택
- Python 3.x
- Scrapy: 웹 크롤링 프레임워크
- Pandas: 데이터 처리 및 Excel 변환
- Google Colab: 개발 환경

## 프로젝트 구조
books_scraper/
- books_spider.py (Scrapy 크롤링 스파이더)
- books_data.json (수집된 데이터 JSON)
- books_data.xlsx (수집된 데이터 Excel)
- README.md (프로젝트 설명)

## 실행 방법

1. 필요한 패키지 설치
pip install scrapy pandas openpyxl

2. 크롤러 실행
scrapy runspider books_spider.py

3. 결과 확인
- books_data.json: JSON 형식의 크롤링 결과
- books_data.xlsx: Excel 형식의 크롤링 결과

## 주요 기능
1. 전체 페이지 크롤링: 50개 페이지 자동 순회
2. 상세 정보 수집: 각 책의 상세 페이지 접근하여 카테고리 수집
3. 데이터 저장: JSON과 Excel 두 가지 형식으로 저장

## 크롤링 프로세스
1. 메인 페이지에서 책 목록 추출
2. 각 책의 상세 페이지로 이동
3. 제목, 가격, 별점, 재고, 이미지, 카테고리 수집
4. 다음 페이지로 이동 (50페이지까지 반복)
5. JSON 파일로 자동 저장

## 작성자
최주희 (Choi Juhee)

## 작성일
2026년 1월 11일

## 참고사항
- 이 프로젝트는 교육 목적으로 제작되었습니다
- Books to Scrape는 크롤링 연습용 웹사이트입니다
