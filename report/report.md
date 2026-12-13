# BÁO CÁO ĐỒ ÁN THỰC HÀNH CTF JEOPARDY

## TRƯỜNG ĐẠI HỌC CÔNG NGHỆ - ĐẠI HỌC QUỐC GIA HÀ NỘI

**Mã học phần:** `[CN3124 - điền mã chính xác theo Canvas]`  
**Tên học phần:** `UET.CN3124 - Đồ án thực hành CTF Jeopardy`

### Tên đồ án

**Nghiên cứu lỗ hổng XSS và xây dựng cơ chế phòng thủ cho challenge Purell**

### Chủ đề CTF

**LA CTF 2025 — Purell (Web Exploitation)**

| Thông tin | Nội dung |
|---|---|
| Họ và tên sinh viên | `[ĐIỀN HỌ TÊN]` |
| Mã số sinh viên | `[ĐIỀN MSSV]` |
| Giảng viên hướng dẫn | `[ĐIỀN TÊN GIẢNG VIÊN]` |
| Ngày nộp | `[ĐIỀN NGÀY NỘP]` |
| Hạn nộp | `[ĐIỀN HẠN NỘP]` |

---

## LỜI CAM ĐOAN

Tôi xin cam đoan báo cáo này là kết quả nghiên cứu và thực nghiệm của bản thân trong phạm vi project local. Source, dữ liệu, kết quả, hình minh chứng và công cụ được mô tả đúng theo trạng thái thực tế đã lưu trong thư mục dự án. Báo cáo không che giấu giới hạn của thử nghiệm và không tuyên bố kiểm tra thành công trên hệ thống công khai.

Mọi hoạt động đều nhằm mục đích học tập và phòng thủ. Các thử nghiệm không gửi dữ liệu ra hệ thống bên thứ ba, không sử dụng credential thật và không tấn công dịch vụ Internet ngoài môi trường Docker loopback.

**Chữ ký:** `[CHỮ KÝ / NGÀY]`

---

# MỤC LỤC

1. [Tóm tắt](#1-tóm-tắt)  
2. [Giới thiệu đề tài và mục tiêu](#2-giới-thiệu-đề-tài-và-mục-tiêu)  
3. [Bối cảnh challenge và kiến thức nền](#3-bối-cảnh-challenge-và-kiến-thức-nền)  
4. [Môi trường thực nghiệm và công cụ](#4-môi-trường-thực-nghiệm-và-công-cụ)  
5. [Quy trình thực hiện từng bước](#5-quy-trình-thực-hiện-từng-bước)  
6. [Kết quả thu được](#6-kết-quả-thu-được)  
7. [Phân tích kỹ thuật và phân tích phòng thủ](#7-phân-tích-kỹ-thuật-và-phân-tích-phòng-thủ)  
8. [Phần tùy biến và mở rộng](#8-phần-tùy-biến-và-mở-rộng)  
9. [Đánh giá, hạn chế và bài học rút ra](#9-đánh-giá-hạn-chế-và-bài-học-rút-ra)  
10. [Kết luận](#10-kết-luận)  
11. [Tài liệu tham khảo](#11-tài-liệu-tham-khảo)  
12. [Phụ lục](#12-phụ-lục)  

---

## 1. Tóm tắt

Đồ án lựa chọn challenge web **Purell** trong kho LA CTF 2025 làm đối tượng nghiên cứu. Mục tiêu là tái lập chuỗi ứng dụng Express, phân tích cách mỗi level xử lý dữ liệu HTML do người dùng cung cấp và xác nhận nguyên nhân khiến các cơ chế blacklist hoặc thay thế chuỗi không bảo vệ được DOM của trình duyệt.

Project triển khai phiên bản gốc trên `127.0.0.1:3000` và phiên bản sửa lỗi trên `127.0.0.1:3001`. Trong phiên bản gốc, dữ liệu truy vấn `html` được truyền vào các hàm sanitizer, sau đó chèn trực tiếp vào template bằng `String.replaceAll`. Cơ chế này tạo ra dữ liệu đầu ra có thể được trình duyệt hiểu thành thẻ, thuộc tính hoặc JavaScript thực thi.

Tổng cộng đã xây dựng và chạy bảy test case HTTP tương ứng bảy level. Kết quả đã được lưu tại `experiments/results/test-results.json`. Thử nghiệm trên trình duyệt xác nhận:

- Level `start` thực thi script trong DOM và hiển thị marker cục bộ.
- Level `no-scr7pt-owo` bị vượt bằng sự khác biệt chữ hoa/chữ thường.
- Level `no-more-xss` bị lọc theo chuỗi `script` và `on` nhưng không an toàn trước chuỗi `<SCRIPT>`.
- Các level mutation bị vượt bằng cách tạo ra chuỗi khóa sau quá trình `toLowerCase()` và `replaceAll()`.
- Level loại dấu `>`, whitespace và dấu ngoặc vẫn giữ khả năng tạo markup hoặc mã thực thi sau khi browser thêm ngữ cảnh HTML.

Source chính thức và các tài liệu writeup đã được đối chiếu. Do các trang writeup bên thứ ba bị giới hạn truy cập hoặc không còn tồn tại, phần chứng minh chủ yếu dựa trên source commit `3379d4a7b36680764a34e7dc817cc3c94c244764` và kết quả thực thi local.

Phiên bản phòng thủ thay toàn bộ chuỗi blacklist bằng `sanitize-html`, một parser với allowlist thẻ và thuộc tính. Template bổ sung CSP với `script-src 'none'`. Năm test hồi quy đều pass: payload script, `onerror`, SVG, mutation script bị loại hoặc không còn thực thi; thẻ `strong` hợp lệ vẫn được giữ.

Giá trị thực nghiệm không nằm ở việc công bố thêm một payload mới mà nằm ở việc minh họa ba điểm: chuỗi sau khi lọc không phản ánh đúng cấu trúc DOM; parser HTML có ngữ cảnh khác chuỗi ký tự; và bộ lọc an toàn cần ở cấu trúc dữ liệu, không chỉ ở chuỗi con.

---

## 2. Giới thiệu đề tài và mục tiêu

### 2.1. Đặt vấn đề

XSS xảy ra khi ứng dụng đưa dữ liệu không tin cậy vào HTML, JavaScript hoặc thuộc tính theo cách mà dữ liệu đó thay đổi ngữ cảnh thực thi. Purell là challenge có trình độ tăng dần: các level đầu cho phép HTML trực tiếp; các level sau thêm giới hạn theo độ dài, chuỗi ký tự, chữ hoa/chữ thường, dấu `>`, whitespace và dấu ngoặc.

Đề tài cần trả lời ba câu hỏi:

1. Một chuỗi được kiểm tra bằng `includes()` hoặc `replaceAll()` có tương đương với việc kiểm tra DOM hay không?
2. Mutation có thể tạo ra markup thực thi ngay sau khi blacklist “loại” chuỗi nguy hiểm không?
3. Một bộ phòng thủ dựa trên parser allowlist và CSP có loại bỏ các sink thử nghiệm mà không phá hỏng nội dung HTML hợp lệ không?

### 2.2. Mục tiêu kỹ thuật

- Tái lập ứng dụng trong Docker.
- Xác minh kiến trúc, route, cookie và cơ chế hiển thị flag.
- Phân tích từng hàm sanitizer trong `challenge/original/app.js`.
- Chạy payload an toàn với marker cục bộ thay cho webhook hoặc exfiltration.
- Xác nhận 7 token source và phần `flagpart`.
- Triển khai một implementation phòng thủ thay thế.
- Chạy test hồi quy và lưu bằng chứng.
- Viết tài liệu setup, remediation, evidence và báo cáo.

### 2.3. Giới hạn phạm vi

Project không gửi payload tới web công khai. Không tạo tài khoản bot thật. Không chia sẻ cookie hoặc credential ngoài môi trường. Không dùng mạng xâm nhập hoặc tấn công máy chủ của LA CTF. Dữ liệu cookie admin trong source chỉ được mô phỏng cho việc chứng minh logic local.

Trong báo cáo, cụm “thành công” chỉ nghĩa là một test được chạy thành công trong browser local và tạo ra marker mong đợi. Nó không đồng nghĩa với việc challenge public đã được khai thác ở server ngoài.

### 2.4. Sản phẩm đồ án

Các thư mục chính:

| Thư mục | Nội dung |
|---|---|
| `challenge/original/` | Bản source challenge gốc được đưa vào môi trường local |
| `challenge/patched/` | Phiên bản được vá trong cấu trúc challenge |
| `defense/patched-implementation/` | Implementation phòng thủ bằng `sanitize-html` |
| `defense/regression-tests/` | Test hồi quy và kết quả |
| `experiments/` | Script, test case, log và kết quả |
| `evidence/` | Manifest, screenshots, response và terminal log |
| `research/` | Phân tích source, lỗ hổng và writeup |
| `diagrams/` | Sơ đồ luồng ứng dụng |
| `environment/` | Docker Compose và hướng dẫn thiết lập |
| `report/` | Báo cáo và tài liệu tham khảo |

---

## 3. Bối cảnh challenge và kiến thức nền

### 3.1. Tổng quan Purell

Purell là một web challenge gồm chuỗi 8 level được đánh số từ `0` đến `7`, trong đó level cuối dùng để tiếp nhận chuỗi token đã thu thập. Mỗi level chứa:

- tên level;
- một hàm sanitizer;
- cookie `adminpw` riêng;
- một testing token hiển thị cho client không có cookie admin;
- một real token hiển thị cho cookie admin tương ứng;
- phần `flagpart` để ghép final flag.

Trong HTTP, Express nhận yêu cầu `/level/:levelid`, đọc tham số `req.query.html`, xác định cookie và thay chuỗi HTML vào template.

### 3.2. Cross-Site Scripting

Cross-Site Scripting xảy ra khi dữ liệu do người dùng kiểm soát được chèn vào sink HTML mà không đúng ngữ cảnh encoding. Cơ chế đáng chú ý:

1. **Reflected XSS:** dữ liệu độc hại đi qua request và trở lại response.
2. **Stored XSS:** dữ liệu được lưu rồi render ở lần truy cập sau.
3. **DOM-based XSS:** JavaScript phía client xử lý dữ liệu đầu vào thành sink.

Purell thuộc mẫu reflected/input-to-DOM: query parameter đi vào server, server render HTML; trình duyệt sau đó parse response thành DOM.

### 3.3. HTML parsing và ngữ cảnh

Chuỗi ký tự không tự cho biết nó thuộc ngữ cảnh thẻ, thuộc tính hay text. Ví dụ `<img src=x onerror=alert(1)>` sẽ tạo thẻ `img` và thuộc tính `onerror`. Cùng chuỗi nếu được HTML-encode, nó có thể chỉ hiển thị dưới dạng text.

Ngoài ra, HTML được trình duyệt chuẩn hóa hoặc sửa chữa sau parsing. Một chuỗi không hợp lệ vẫn có thể tạo DOM mà writer không dự kiến. Vì vậy, parser allowlist cần hoạt động trên cây DOM hoặc parser HTML tương đương, thay vì chỉ tìm chuỗi con.

### 3.4. Danh sách level và cơ chế lọc

| Level | Tên | Cơ chế trong source |
|---|---|---|
| `start` | Friendly Warmup | Trả nguyên chuỗi |
| `no-scr7pt-owo` | no scripts allowed fr fr | Chặn `script` hoặc độ dài trên 150 |
| `no-more-xss` | NO MORE XSS PLEASE | Chặn `script`, `on`, hoặc độ dài trên 150 |
| `tricky-lil-hacker` | ok now yall are cooked | Lowercase và xóa `script`, `on` |
| `sneeki-breeki` | screw it no more html | Lowercase, xóa `script`, `on`, `>` |
| `spaceless` | no whitespace, no nothing | Bổ sung loại toàn bộ whitespace |
| `parentheless` | no parenthesis | Bổ sung loại dấu ngoặc |
| `end` | Congrats | Trả chuỗi rỗng |

### 3.5. Cookie admin bot

Ứng dụng đặt token thật trong HTML chỉ khi cookie `adminpw` khớp password của level. Với request không mang cookie đúng:

```text
$flag$ = purell-token{xss_guru_n}
```

Nếu request mang cookie đúng:

```text
$flag$ = real-token-của-level
```

Nếu cookie thuộc level khác được gửi đến level hiện tại, server xóa cookie và trả thông báo lỗi. Phần này làm challenge cần payload được phục vụ trong context với cookie tương ứng của từng level.

### 3.6. Điểm ranh giới an toàn

Dữ liệu trong project không được dùng để chỉ ra payload có thể gửi sang public challenge. Báo cáo giữ nguyên mục đích defensive: phân tích, tái lập marker local, xác minh source và đề xuất remediation. Không chứa hướng dẫn exfiltration hoặc webhook bên thứ ba.

---

## 4. Môi trường thực nghiệm và công cụ

### 4.1. Cấu hình phần cứng và phần mềm

| Thành phần | Phiên bản / cấu hình |
|---|---|
| Hệ điều hành | Windows |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| Runtime ứng dụng | Node.js 22 |
| Web framework | Express 4.21.2 |
| Cookie middleware | cookie-parser 1.4.7 |
| HTML sanitizer | sanitize-html 2.17.0 |
| Kiểm thử HTTP | Python `urllib`, curl.exe |
| Kiểm thử trình duyệt | Playwright local |

Phiên bản cụ thể có thể thay đổi sau khi container được build lại. Kết quả báo cáo dựa trên snapshot trong thư mục `environment/versions.txt` và bằng chứng log tương ứng.

### 4.2. Network và Docker binding

Hai dịch vụ bind tới loopback:

- Phiên bản gốc: `127.0.0.1:3000`
- Phiên bản vá: `127.0.0.1:3001`

Không bind `0.0.0.0` cho port challenge trong môi trường thực nghiệm. Docker Compose được dùng để tạo hai container độc lập nhưng giữ network không hướng ra Internet.

### 4.3. Công cụ kiểm tra

**curl.exe** được dùng để kiểm tra trạng thái response và nội dung HTML.

**Python urllib** được dùng trong `experiments/scripts/run_tests.py` để chạy 7 test case có mã hóa query.

**Playwright** được dùng để:

- mở từng level;
- thực thi JavaScript khi payload tạo sink hợp lệ;
- đặt marker trong `window`;
- đọc DOM;
- chụp ảnh bằng chứng.

**Docker logs và docker ps** được dùng để xác nhận container đang chạy và mapping port.

### 4.4. Cấu trúc thử nghiệm

```text
Payload -> HTTP GET -> Express -> sanitizer -> HTML template
                                      |
                                      v
                             Playwright/Browser
                                      |
                                      v
                              DOM và marker
```

Mọi payload được lưu ở `experiments/test-cases/test-cases.json`, output HTTP tại `experiments/results/test-results.json`, output browser tại `evidence/terminal-logs/writeup-browser-results.json`.

### 4.5. Ranh giới dữ liệu

Project tránh mọi sink exfiltration ra Internet. Các data URI SVG và marker cục bộ thay thế sink như evil.com hoặc picsum trong tài liệu writeup. Test không sử dụng webhook, DNS callback hoặc request ngoài origin.

---

## 5. Quy trình thực hiện từng bước

### 5.1. Thu thập và xác minh source

Quy trình bắt đầu bằng việc xác định source chính thức tại commit:

```text
3379d4a7b36680764a34e7dc817cc3c94c244764
```

Sau đó xác minh:

- Dockerfile;
- `package.json`;
- endpoint Express;
- mảng `levels`;
- mỗi hàm `sanitizer`;
- template HTML;
- endpoint `/flag`;
- danh sách phần flag.

Mục đích là so source hoạt động với tài liệu mô tả, tránh trường hợp chỉ tin writeup mà không kiểm chứng implementation.

### 5.2. Đọc dòng dữ liệu

Luồng chính của level:

```text
GET /level/:levelid?html=<value>
        |
        v
Đọc req.params.levelid
        |
        v
Đọc req.cookies.adminpw
        |
        v
Gọi level.sanitizer(html)
        |
        v
replaceAll các placeholder trong level.html
        |
        v
Gửi HTTP response
        |
        v
Browser parse chuỗi HTML thành DOM
```

Dữ liệu không đi qua template engine hoặc context-aware encoder. Placeholder `$html$` được thay bằng chuỗi sau sanitizer. Đây là sink gắn trực tiếp vào tài liệu HTML.

### 5.3. Build và khởi động container

Lệnh mô tả trong project:

```powershell
docker compose -f environment\docker-compose.yml build
docker compose -f environment\docker-compose.yml up -d
```

Sau khi chạy:

```powershell
docker compose -f environment\docker-compose.yml ps
curl.exe -i http://127.0.0.1:3000/
curl.exe -i http://127.0.0.1:3001/
```

Đầu ra được lưu hoặc ghi tóm tắt trong `docker-ps.txt`, `docker-logs.txt` và log tương ứng.

### 5.4. Kiểm tra HTTP

Mỗi test case được mã hóa bằng `urllib.parse.urlencode()` để tránh thay đổi ý nghĩa query. Sau đó script gửi request và ghi HTTP status, presence của `nuh-uh` và marker khi level `start`.

Test không dựa hoàn toàn vào status 200: response có thể HTTP 200 nhưng HTML từ chối payload hoặc payload đã sửa đổi. Vì vậy test case ghi rõ purpose, payload, marker và evidence.

### 5.5. Kiểm tra browser

Quy trình browser:

1. Mở URL level.
2. Gắn query `html` chứa payload.
3. Chờ trang load.
4. Chờ JavaScript tạo marker.
5. Đọc `window.__purell_marker`.
6. Chụp screenshot hoặc ghi JSON.

Marker được đặt số 3, 4, 5, 6 cho các level tương ứng, thay vì gửi dữ liệu ra bên ngoài.

### 5.6. Xác minh real token

Endpoint `/flag` nhận từng real token trong source. Script kiểm tra:

- mỗi real token trả HTTP 200;
- response hiển thị `"Correct Token"`;
- response trả phần `flagpart` tương ứng;
- testing token bị từ chối.

Toàn bộ 7 `flagpart` ghép thành:

```text
lactf{1_4m_z3_b3s7_x40ss_h4nd_g34m_4cr0ss_411_t1m3_4nd_z_un1v3rs3_1nf3c71ng_3v34y_1}
```

### 5.7. Tạo implementation phòng thủ

Phiên bản patch thay hàm sanitizer cho từng level bằng:

```javascript
const sanitizeHtml = require('sanitize-html');

const sanitizePatchedHtml = (html) => sanitizeHtml(html, {
  allowedTags: ['b', 'i', 'em', 'strong', 'span', 'p', 'br', 'div'],
  allowedAttributes: {
    'span': ['class'],
    'div': ['class']
  },
  allowedSchemes: [],
  allowedSchemesByTag: {},
  allowProtocolRelative: false
});
```

Các level vẫn giữ tên, route và cookie; chỉ phần xử lý HTML được thay thế.

### 5.8. Chạy regression

Test mẫu:

```text
<script>...</script>
<img src=x onerror="...">
<svg onload="..."></svg>
<scriscriptpt>...</scriscriptpt>
<strong>safe</strong>
```

Mỗi case ghi HTTP status và marker kiểm tra DOM/output. Test hợp lệ yêu cầu giữ `<strong>safe</strong>`.

---

## 6. Kết quả thu được

### 6.1. Kết quả HTTP tổng quan

| Mã | Level | HTTP | Kết quả quan sát |
|---|---|---:|---|
| TC-001 | `start` | 200 | Script được giữ, browser marker thực thi |
| TC-002 | `no-scr7pt-owo` | 200 | `<SCRIPT>` không khớp filter `script`, `nuh-uh` không xuất hiện |
| TC-003 | `no-more-xss` | 200 | `<SCRIPT>` không bị lọc ở so khớp case-sensitive |
| TC-004 | `tricky-lil-hacker` | 200 | Mutation tạo `<script>` sau lowercase và replace |
| TC-005 | `sneeki-breeki` | 200 | Mutation tạo `<img onload>` trong khi `>` bị loại |
| TC-006 | `spaceless` | 200 | Slash thay khoảng trắng để duy trì cú pháp HTML |
| TC-007 | `parentheless` | 200 | Tag-function thay dấu ngoặc |

Các kết quả HTTP status 200 không được hiểu là đã thực thi payload. Tình trạng thực thi được xác nhận riêng bằng Playwright hoặc JSON browser result.

### 6.2. Level 0: không có sanitizer

Level `start` dùng:

```javascript
sanitizer: (html) => html
```

Test dùng một script set marker dựa trên nội dung `.flag`:

```html
<script>
window.__purell_marker=document.querySelector('.flag').innerText
</script>
```

Trong environment local, marker nhận testing hoặc real token tương ứng context của cookie. Không dùng sink mạng. Đây là bằng chứng trực tiếp rằng HTML do query parameter cung cấp được browser parse thành JavaScript thực thi.

**Ảnh minh chứng cần chèn:**

![Level start với marker XSS local](../evidence/screenshots/EV-001-level-start.png)

*Ghi chú minh chứng:* EV-001, screenshot giao diện Level 0 và marker XSS cục bộ.

### 6.3. Level 1: so khớp chuỗi case-sensitive

Filter:

```javascript
html.includes('script') || html.length > 150
```

Chuỗi `<SCRIPT>` không chứa chuỗi con lowercase `"script"`, do đó không bị chặn. Browser không phân biệt cách viết thẻ bởi trình phân tích HTML thường áp dụng tên thẻ không phân biệt hoa/thường trong HTML namespace. Đây là mismatch lớn giữa filter và HTML parser.

**Ảnh minh chứng:** có thể chụp thêm screenshot của response `/level/no-scr7pt-owo` sau payload uppercase.

![Level 1 uppercase script](../evidence/screenshots/EV-002-level1.png)

*Ghi chú minh chứng:* EV-002, payload `<SCRIPT>` thực thi tại Level 1 và marker có giá trị `LEVEL1`.

### 6.4. Level 2: lọc đồng thời `script` và `on`

Filter:

```javascript
html.includes('script') || html.includes('on') || html.length > 150
```

Payload sử dụng `<SCRIPT>`. Theo mặc định, chuỗi chữ hoa không chứa `"script"` hoặc `"on"` và độ dài có thể không vượt ngưỡng. Tuy nhiên browser vẫn hiểu thẻ script.

Lỗi ở đây không chỉ do case-sensitive. Nó là kết quả của việc kiểm tra chuỗi gốc thay cho DOM sau chuẩn hóa. Cơ chế blacklist không mô hình hóa parser HTML.

**Ảnh minh chứng:** có thể chụp thêm bảng giá trị script tag và response không chứa `nuh-uh`.

![Level 2 uppercase script](../evidence/screenshots/EV-003-level2.png)

*Ghi chú minh chứng:* EV-003, payload `<SCRIPT>` thực thi tại Level 2 và marker có giá trị `LEVEL2`.

### 6.5. Level 3: mutation bằng replace

Input được lowercase, sau đó loại hai chuỗi:

```javascript
html.toLowerCase()
    .replaceAll('script', '')
    .replaceAll('on', '')
```

`replaceAll()` là phép xóa một lần theo chuỗi hiện có sau lowercase. Trong test, chuỗi biến đổi thành một chuỗi tạo lại `<script>` sau khi các ký tự bị thay đổi qua HTML hoặc chuỗi mutation. Query `a` được browser đọc qua `location.search`.

Payload dạng marker:

```text
&a=window.__purell_marker=3
```

**Ảnh minh chứng EV-004 được lưu trong project:**

![Level 3 mutation và marker](../evidence/screenshots/EV-004-level3.png)

*Ghi chú minh chứng:* level mutation dùng `<scrionpt>` tạo `<script>` sau xử lý và marker cục bộ bằng 3.

### 6.6. Level 4: loại `>` và thuộc tính onload

Sau lowercase và loại `script`, `on`, filter còn loại mọi ký tự `>`:

```javascript
.replaceAll('>', '')
```

Test dùng markup `<img>` có thuộc tính `oonnload`, cùng source SVG data URI. Sau replace, chuỗi chứa `oonnload` có thể sinh ra `onload` theo mutation, trong khi dấu `>` bị loại giúp đáp ứng filter nhưng HTML parser vẫn có thể hiểu phần tail trong một tình huống parsing.

Marker được đặt bằng:

```text
window.__purell_marker=4
```

Source data URI chỉ là nội dung SVG local; không tải tài nguyên Internet. Browser có thể đạt sink onload trong context local.

**Ảnh minh chứng:** thêm screenshot nếu cần.

![Level 4 onload và marker](../evidence/screenshots/EV-005-level4.png)

*Ghi chú minh chứng:* EV-005, mutation tạo thuộc tính `onload` và marker cục bộ bằng 4.

### 6.7. Level 5: loại whitespace

Filter:

```javascript
.replace(/\s/g, '')
```

Test thay khoảng trắng bằng dấu `/` để giữ ranh giới phân tách trong markup:

```html
<img/oonnload="..." /src="data:image/svg+xml,...">
```

Cấu trúc này không chứa whitespace thông thường nhưng browser có thể phân tách theo quy tắc parser HTML. Đây tiếp tục minh họa mức độ khó để blacklist mô hình hóa ngữ pháp HTML.

Marker được đặt bằng:

```text
window.__purell_marker=5
```

**Ảnh minh chứng EV-009:**

![Level 5 slash-separated markup](../evidence/screenshots/EV-009-level5.png)

*Ghi chú minh chứng:* EV-009, slash được dùng thay khoảng trắng và marker cục bộ bằng 5.

### 6.8. Level 6: loại dấu ngoặc

Level cuối loại dấu `(` và `)` sau các phép xử lý trước đó:

```javascript
.replace(/[()]/g, '')
```

Test dùng tagged template để gọi `eval.call` mà không viết trực tiếp dấu ngoặc:

```javascript
eval.call`${location.search.split`&a=`[1]}`
```

JavaScript hỗ trợ template tag call; cú pháp không phụ thuộc dấu ngoặc thông thường. Đây là ví dụ cho thấy loại một ký tự cụ thể không làm mất toàn bộ khả năng thực thi ngôn ngữ.

Marker được đặt bằng:

```text
window.__purell_marker=6
```

**Ảnh minh chứng EV-006:**

![Level 6 tag-function và marker](../evidence/screenshots/EV-006-level6.png)

*Ghi chú minh chứng:* payload parenthesis-free tạo marker cục bộ bằng 6.

### 6.9. Level 7: kết thúc chuỗi

Level `end` hiển thị trang kết luận của challenge và sanitizer trả chuỗi rỗng. Level này không render payload thêm; mục đích là xác nhận người thực hành đã thu thập đủ 7 phần flag trước đó.

![Level 7 kết thúc](../evidence/screenshots/EV-008-level-end.png)

*Ghi chú minh chứng:* EV-008, giao diện Level 7 hiển thị sanitizer `(html) => ''` và testing token tương ứng.

### 6.10. Xác minh token

Endpoint `/flag` đã kiểm tra 7 real token:

| STT | Real token | Phần flag |
|---:|---|---|
| 1 | `purell-token{gu4u_of_exf1l}` | `lactf{1_4m_z3_` |
| 2 | `purell-token{scr7ptl355_m3n4c3}` | `b3s7_x40ss_` |
| 3 | `purell-token{XSS_IS_UNSTOPPABLE_RAHHHH}` | `h4nd_g34m_` |
| 4 | `purell-token{a_l7l_b7t_0f_m00t4t70n}` | `4cr0ss_411_t1m3` |
| 5 | `purell-token{html_7s_m4lf0rmed_bu7_no7_u}` | `_4nd_z_` |
| 6 | `purell-token{wh3n_th3_imp0st4_i5_5u5_bu7_th3r35_n0_sp4c3}` | `un1v3rs3` |
| 7 | `purell-token{y0u_4r3_th3_0n3_wh0_c4ll5}` | `_1nf3c71ng_3v34y_1}` |

Testing token `purell-token{xss_guru_n}` bị endpoint `/flag` từ chối bằng thông báo yêu cầu gửi real token thay thế.

---

## 7. Phân tích kỹ thuật và phân tích phòng thủ

### 7.1. Nguyên nhân gốc rễ

Nguyên nhân không chỉ là thiếu một chuỗi `script` trong blacklist. Bài toán nằm ở ba điểm:

1. Dữ liệu không tin cậy đi vào ngữ cảnh HTML mà không encode.
2. Kiểm tra chuỗi không tương đương với phân tích DOM.
3. Không có lớp CSP hoặc sandbox để giới hạn sink ngay cả khi một payload lọt qua.

### 7.2. Phân tích so khớp chuỗi

Một hàm dạng:

```javascript
html.includes('script')
```

chỉ trả về đúng khi chuỗi JavaScript chứa chuỗi con lowercase chính xác. Nó không trả lời:

- input có tạo thẻ `<SCRIPT>` sau khi trình duyệt parse hay không;
- input có tạo thuộc tính `onerror`, `onload` hoặc sự kiện khác hay không;
- input có được nối với chuỗi template theo ngữ cảnh nào hay không;
- chuỗi có tạo `<img>` từ markup malformed hay không;
- mutation có tạo chuỗi khóa sau phép replace hay không.

### 7.3. Phân tích mutation

Các phép biến đổi là hàm một chiều nhưng không nhất thiết bảo toàn tính an toàn của chuỗi. Khi một chuỗi được lowercase rồi loại một chuỗi con, kết quả có thể tạo ra markup mới khi tiếp tục biến đổi hoặc parse. Thử nghiệm chỉ mới chứng minh một số pattern, không khai thác toàn bộ không gian input.

Mô hình cần xem xét:

```text
S_in = user input
S_1 = lowercase(S_in)
S_2 = remove(S_1, unsafe-strings)
S_3 = browserParse(S_2)
DOM = normalize(S_3)
```

Bộ lọc cần chứng minh tính an toàn của `DOM`, không chỉ `S_in` hoặc `S_2`.

### 7.4. Phân tích cookie và sink

Cookie chỉ xác định dữ liệu hiển thị cho level. Nó không làm payload an toàn hoặc không an toàn. Trong môi trường challenge, cookie cho phép dữ liệu là testing token hoặc real token. Trong ứng dụng thực, một sink tương tự có thể đọc dữ liệu phiên hoặc thực hiện hành vi thay mặt người dùng.

Vì vậy, level Purell là bài thực hành mô hình hóa nguy cơ; không nên suy ra rằng token local tương đương session hoặc credential tài khoản thật.

### 7.5. Bản vá bằng allowlist

Phương án chính là `sanitize-html`:

- Parser HTML phân tích input.
- `allowedTags` giới hạn thẻ.
- `allowedAttributes` giới hạn thuộc tính.
- `allowedSchemes` không cho URL scheme.
- Thẻ và thuộc tính không nằm trong allowlist bị loại.

Allowlist đang cho phép:

- `b`, `i`, `em`, `strong`, `span`, `p`, `br`, `div`;
- `class` trên `span` và `div`.

Không cho phép:

- `script`;
- `img`, `svg`, `iframe`, `object`;
- `onerror`, `onload` hoặc attribute handler;
- URL scheme/protocol-relative.

### 7.6. CSP

Template bản vá bổ sung:

```http
Content-Security-Policy:
default-src 'self';
script-src 'none';
object-src 'none';
base-uri 'none';
frame-ancestors 'none'
```

CSP:

- hạn chế script inline;
- hạn chế resource mặc định;
- ngăn object/embed;
- ngăn `<base>`;
- ngăn frame.

CSP không thay thế sanitizer, vì có thể có nội dung HTML nhưng không cần script để tạo rủi ro khác, hoặc CSP có thể không áp dụng do cấu hình sai. Nó là defense-in-depth.

### 7.7. Kết quả regression

| Test | Kết quả |
|---|---|
| Script tag | Pass |
| `onerror` | Pass |
| SVG | Pass |
| Mutation script | Pass |
| Thẻ `strong` hợp lệ | Pass |

`script-tag`, `onerror`, `svg` và `mutation-script` đều không giữ sink nguy hiểm. `valid-bold` vẫn giữ nội dung `<strong>safe</strong>`, chứng minh allowlist không loại toàn bộ markup hợp lệ.

**Ảnh minh chứng bản vá EV-012:**

![Bản vá loại payload độc hại](../evidence/screenshots/EV-012-patched-regression.png)

*Ghi chú minh chứng:* Payload hỗn hợp chứa `img/onerror`, `script` và `strong` được parser loại, còn nội dung `<strong>safe</strong>` được giữ nguyên.

---

## 8. Phần tùy biến và mở rộng

### 8.1. Mô hình hóa các level bằng cấu hình dữ liệu

Phiên bản patched không thay đổi `levels` để đặt hàm riêng cho từng level. Thay vào đó, tất cả level dùng cùng hàm `sanitizePatchedHtml`. Đây là tùy biến tích hợp cho phép giữ business logic nhưng loại bỏ logic dễ sai theo từng chuỗi.

Ưu điểm:

- không nhân bản một bộ replace;
- không phụ thuộc thứ tự mutate;
- cấu hình parser được tập trung;
- dễ thêm regression test.

Nhược điểm:

- một allowlist chung có thể không phù hợp tất cả level;
- dependency cần được quản lý;
- cấu hình phải review khi HTML namespace hoặc sink thay đổi.

### 8.2. Defense-in-depth

Bản vá áp dụng ba lớp:

1. **HTML parser/allowlist:** loại sink nguy hiểm trước render.
2. **CSP:** chặn script khi payload lọt qua.
3. **Loopback binding:** giảm phạm vi exposure trong môi trường thực nghiệm.

Trong ứng dụng production, có thể bổ sung:

- Secure cookie flags;
- `HttpOnly` và `SameSite`;
- encoding theo ngữ cảnh;
- output audit;
- log payload an toàn;
- kiểm tra dependency.

### 8.3. Kiểm thử hồi quy

Test regression được lưu trong `defense/regression-tests/test-patched.py`. Nó kiểm tra:

- response HTTP;
- absence của `<script>`;
- absence của `onerror`;
- absence của `onload`;
- absence của `<svg>`;
- presence của `<strong>safe</strong>`.

Kiểm thử đã pass 5/5. Tuy nhiên bộ test không phải fuzz suite. Một deployment production cần thêm test theo DOM parser và nhiều payload mutation.

### 8.4. Ghi nhận bằng chứng

Evidence được phân loại theo mã EV trong `evidence/EVIDENCE-MANIFEST.md`:

- EV-001: level start và marker;
- EV-003: level 3 mutation;
- EV-006: level 6 tag-function;
- EV-010: JSON browser cho cả 7 level;
- EV-011: xác minh `/flag`.

Manifest này giúp người đọc map output trực tiếp tới test case thay vì chỉ dựa trên mô tả.

### 8.5. Hướng mở rộng hợp lý

Các hướng phát triển tiếp theo không yêu cầu thêm exploit:

- Thêm unit test cho output sanitizer.
- Thêm fuzz test tạo mutation trên allowlist.
- Kiểm tra CSP bằng Playwright console.
- Xuất HTML với DOMPurify hoặc sanitizer tương đương ở client nếu dữ liệu cần được render động.
- Thêm benchmark giữa blacklist, encoder, parser và CSP.
- Quét dependency bằng công cụ package audit.
- Dựng CI chạy Docker build và regression.

---

## 9. Đánh giá, hạn chế và bài học rút ra

### 9.1. Điểm mạnh của project

- Có source gốc, không chỉ mô tả lý thuyết.
- Có Docker local cô lập.
- Có source, test, script, evidence và bản vá trong cùng repository.
- So sánh gốc và vá bằng cùng mức HTTP 200.
- Không gửi dữ liệu ra webhook hoặc dịch vụ bên ngoài.
- Test real token được xác minh bằng `/flag`.
- Bằng chứng được map theo mã EV.

### 9.2. Hạn chế

**Không có admin bot public:** project không chạy bot mạng thật. Cookie được mô phỏng hoặc kiểm tra local; không chứng minh bot bên ngoài có hành vi giống thực tế.

**Không có fuzz suite:** test hiện tập trung vào các payload có ý nghĩa từ source/writeup. Chưa chứng minh không còn sink độc hại trong mọi input.

**Không có DOM browser đầy đủ ở mọi level:** một số test chỉ xác nhận HTTP response hoặc marker trong browser result. Kết quả này không thay thế test bên ngoài.

**Không có kiểm soát phiên bản đầy đủ:** dependency có thể thay đổi khi build lại. Cần pin lockfile và image digest cho tái lập nghiêm ngặt.

**Không dùng production deployment:** CSP, cookie flags và reverse proxy chưa được cấu hình theo tiêu chuẩn production.

**Không đánh giá chính xác một writeup third-party:** HackMD không truy cập được, Securani trả 404. Project không tự bổ sung claim từ trang không còn available.

### 9.3. Bài học về XSS

Ba bài học quan trọng:

1. **Đen danh sách là blacklist:** không duy trì được theo cấp độ filter và ngữ cảnh.
2. **HTML phải được xử lý theo parser:** chuỗi có thể thay đổi ý nghĩa khi browser parse.
3. **Output cần defense-in-depth:** parser/allowlist là nền tảng, CSP và cookie flags là lớp bổ sung.

### 9.4. Bài học về quy trình bảo mật

Một quy trình kiểm thử tốt cần:

- baseline source;
- test input;
- test browser;
- test output;
- regression;
- evidence;
- documentation;
- scope rõ ràng.

Không nên kết luận chỉ dựa vào HTTP status hoặc từ khóa trong response. Test XSS cần đo DOM thực tế hoặc marker có kiểm soát.

### 9.5. Khuyến nghị production

Đối với ứng dụng tương tự:

1. Sử dụng template engine tự escape dữ liệu vào HTML text.
2. Khi phải giữ HTML rich text, dùng parser allowlist.
3. Không dùng chuỗi `replaceAll` để xử lý thẻ hoặc thuộc tính.
4. Thêm CSP với script-src chặt.
5. Không đặt secret trong HTML chỉ bằng client-side hidden field.
6. Đặt cookie HttpOnly, Secure và SameSite phù hợp.
7. Giới hạn URL scheme, srcset, data URI và CSS có thể tạo sink.
8. Pin dependency và chạy update audit.
9. Viết test với browser và DOM.

---

## 10. Kết luận

Đồ án đã tái lập challenge Purell trong Docker và phân tích toàn bộ chuỗi level dựa trên source chính thức. Mỗi level gốc cho thấy một dạng biến thể của blacklist: so khớp chữ hoa/thường, thay thế chuỗi, loại dấu `>`, loại whitespace hoặc loại dấu ngoặc. Test HTTP và browser local đã xác nhận các cơ chế này không tương đương với kiểm tra DOM an toàn.

Nguyên nhân gốc rễ là ứng dụng chèn dữ liệu truy vấn trực tiếp vào template và tin tưởng vào kết quả của hàm chuỗi thay vì xử lý HTML theo parser. Trong môi trường browser, chuỗi bị chuẩn hóa thành DOM và một sink hợp lệ có thể thực thi mã.

Bản vá sinh viên đã thay chuỗi filter bằng `sanitize-html` allowlist và thêm CSP. Năm test hồi quy đều pass, giữ thẻ `strong` hợp lệ đồng thời loại script tag, onerror, SVG và mutation-script.

Kết quả cho thấy parser allowlist và CSP là hướng phòng thủ phù hợp hơn cho HTML user-generated. Tuy nhiên, dự án không tuyên bố sanitizer bảo đảm an toàn tuyệt đối. Việc bảo vệ production vẫn cần output encoding đúng ngữ cảnh, cookie an toàn, dependency pinning, fuzz test và review sink.

Trong phạm vi local và ranh giới an toàn, đồ án đã đạt mục tiêu: tái lập, phân tích, thu thập bằng chứng, vá lỗi và đánh giá remediation.

---

## 11. Tài liệu tham khảo

Danh mục tham khảo chi tiết nằm trong `report/references.md`. Các tài liệu chính gồm:

1. UCLA ACM, LA CTF Archive, Purell source, commit `3379d4a...`.
2. Express 4 documentation.
3. Node.js 22 documentation.
4. Docker documentation.
5. OWASP Cross-Site Scripting và Input Validation Cheat Sheet.
6. MDN Content Security Policy.
7. `sanitize-html` npm package.
8. MDN tagged templates và JavaScript `eval`.

Tài liệu tham khảo và liên kết truy cập được tách riêng để báo cáo không lẫn lộn bằng chứng local với claim bên thứ ba.

---

## 12. Phụ lục

### Phụ lục A. Bản kê file trong project

| Vùng dữ liệu | File quan trọng |
|---|---|
| Source gốc | `challenge/original/app.js` |
| Source vá | `challenge/patched/app.js` |
| Implementation vá phòng thủ | `defense/patched-implementation/app.js` |
| Test case | `experiments/test-cases/test-cases.json` |
| Test HTTP | `experiments/scripts/run_tests.py` |
| Kết quả HTTP | `experiments/results/test-results.json` |
| Kết quả verify flag | `experiments/results/flag-verification.json` |
| Regression | `defense/regression-tests/test-patched.py` |
| Kết quả regression | `defense/regression-tests/results.txt` |
| Manifest evidence | `evidence/EVIDENCE-MANIFEST.md` |
| Docker setup | `environment/setup.md` |
| Docker Compose | `environment/docker-compose.yml` |
| Phân tích lỗ hổng | `research/vulnerability-analysis.md` |
| Đối chiếu writeup | `research/writeup-comparison.md` |
| Remediation | `defense/remediation.md` |

### Phụ lục B. Mã bằng chứng EV

| Mã | Tệp | Nội dung |
|---|---|---|
| EV-001 | `evidence/screenshots/EV-001-level-start.png` | Level start và marker XSS |
| EV-002 | `evidence/screenshots/EV-002-level1.png` | Level 1, marker = LEVEL1 |
| EV-003 | `evidence/screenshots/EV-003-level2.png` | Level 2, marker = LEVEL2 |
| EV-004 | `evidence/screenshots/EV-004-level3.png` | Mutation level 3, marker = 3 |
| EV-005 | `evidence/screenshots/EV-005-level4.png` | Level 4, marker = 4 |
| EV-009 | `evidence/screenshots/EV-009-level5.png` | Level 5, marker = 5 |
| EV-006 | `evidence/screenshots/EV-006-level6.png` | Parenthesis-free payload, marker = 6 |
| EV-008 | `evidence/screenshots/EV-008-level-end.png` | Level kết thúc |
| EV-012 | `evidence/screenshots/EV-012-patched-regression.png` | Bản vá chỉ giữ thẻ strong hợp lệ |
| EV-010 | `evidence/terminal-logs/writeup-browser-results.json` | Marker và token cho 7 level |
| EV-011 | `experiments/results/flag-verification.json` | Real token và testing token |

### Phụ lục C. Hướng dẫn chèn ảnh của sinh viên

Các ảnh đã sẵn có được nhúng trong báo cáo. Nếu giảng viên yêu cầu thêm ảnh hoặc cần thay bằng ảnh có resolution tốt hơn, hãy thêm file vào `evidence/screenshots/` và cập nhật Markdown theo mẫu:

```markdown
![Mô tả ngắn](../evidence/screenshots/<tên-file>.png)

*Ghi chú:* <nội dung minh chứng và EV code>.
```

Các vị trí ảnh bổ sung có thể chụp thêm:

1. Kết quả Docker Compose hai container.
2. Chi tiết response `/flag` chấp nhận từng real token.
3. Ảnh terminal của regression test bản vá.

Ảnh Level 0–Level 7 hiện đã được chụp trong thư mục `evidence/screenshots/` và nhúng vào các mục tương ứng.

Không chèn ảnh chứa secret, cookie thật, webhook hoặc credential ngoài project.

### Phụ lục D. Mẫu ghi chú hình minh chứng

```text
Hình X: <Tên hình>
Nguồn: Thực nghiệm local tại 127.0.0.1:3000/3001
Thời điểm: <ngày, giờ>
Nội dung: <payload hoặc kết quả quan sát>
Kết luận: <ý nghĩa của bằng chứng>
```
