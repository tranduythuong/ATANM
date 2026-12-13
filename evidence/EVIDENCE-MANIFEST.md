# Bản kê bằng chứng

| Mã | Tệp | Giai đoạn | Nội dung chứng minh |
|---|---|---|---|
| EV-001 | `screenshots/EV-001-level-start.png` | Phase 4 | Giao diện Level 0 và marker XSS cục bộ thực thi |
| EV-001 | `terminal-logs/EV-001-browser-result.json` | Phase 4 | marker = true, token testing và DOM được render |
| EV-002 | `responses/TC-001-start.txt` | Phase 4 | Response HTTP 200 của level start với HTML marker |
| EV-002 | `screenshots/EV-002-level1.png` | Phase 4 | Level 1 payload `<SCRIPT>` và marker `LEVEL1` |
| EV-003 | `screenshots/EV-003-level2.png` | Phase 4 | Level 2 payload `<SCRIPT>` và marker `LEVEL2` |
| EV-004 | `screenshots/EV-004-level3.png` | Phase 4 | Level 3 mutation script và marker = 3 |
| EV-005 | `screenshots/EV-005-level4.png` | Phase 4 | Level 4 onload mutation và marker = 4 |
| EV-009 | `screenshots/EV-009-level5.png` | Phase 4 | Level 5 slash-separated markup và marker = 5 |
| EV-006 | `screenshots/EV-006-level6.png` | Phase 4 | Level 6 tag-function payload và marker = 6 |
| EV-008 | `screenshots/EV-008-level-end.png` | Phase 4 | Giao diện Level 7 kết thúc |
| EV-012 | `screenshots/EV-012-patched-regression.png` | Phase 6 | Bản vá loại payload độc hại và giữ `<strong>safe</strong>` |
| EV-003 | `terminal-logs/docker-ps.txt` | Phase 2 | Container và binding loopback |
| EV-004 | `terminal-logs/docker-logs.txt` | Phase 2 | Log khởi động Node.js |
| EV-005 | `experiments/results/test-results.json` | Phase 4 | Kết quả HTTP cho 7 test case |
| EV-006 | `defense/regression-tests/results.txt` | Phase 6 | Regression test bản vá |
| EV-007 | `terminal-logs/rerun-docker-ps.txt` | Phase 8 | Hai container và binding loopback sau reset |
| EV-008 | `screenshots/EV-003-level3.png` | Phase 4 | Level 3 mutation payload tạo script, marker = 3 |
| EV-009 | `screenshots/EV-006-level6.png` | Phase 4 | Level 6 tag-function payload, marker = 6 |
| EV-010 | `terminal-logs/writeup-browser-results.json` | Phase 4 | Marker và token thật cho cả 7 level |
| EV-011 | `experiments/results/flag-verification.json` | Phase 4 | Tất cả 7 token source được `/flag` chấp nhận và testing token bị từ chối |

Tất cả ảnh được chụp từ môi trường challenge local. Không có webhook, token thật hay hệ thống bên ngoài trong test.
