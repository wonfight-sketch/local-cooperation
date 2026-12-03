# 배포 방법
1. 신청현황.csv를 Google Sheets에서 파일 > 가져오기로 등록합니다.
2. 파일 > 공유 > 웹에 게시 > 임베드 > 게시를 선택합니다. 공개 가능한 자료인지 확인합니다.
3. 생성된 iframe 코드의 src 주소만 복사하여 sheets-config.js의 빈 따옴표 안에 넣습니다.
4. 이 폴더의 파일을 GitHub 저장소 루트에 올립니다.
5. Vercel에서 Add New > Project > 해당 저장소 Import > Framework Preset Other > Deploy. Build Command는 비워두고 Output Directory는 기본값을 사용합니다.
6. 배포 URL에서 카드 10개와 Google Sheets 표가 보이는지 확인합니다.

임시 한도: 인구수 × 10,000원. 신청액이 한도 이하이면 승인, 초과하면 반려. 실제 심사 기준에 맞게 변경하세요.
로컬 확인: 이 폴더에서 python -m http.server 8000 실행 후 http://localhost:8000 접속.
