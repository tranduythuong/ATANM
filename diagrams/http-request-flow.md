```mermaid
sequenceDiagram
    participant U as User/Admin bot
    participant E as Express
    participant S as Sanitizer
    participant B as Browser

    U->>E: GET /level/LEVEL?html=PAYLOAD
    E->>E: Đọc cookie adminpw
    E->>S: Truyền query html
    S-->>E: Chuỗi sau filter
    E-->>U: level.html với HTML chèn trực tiếp
    U->>B: Trình duyệt nhận response
    B->>B: Parse HTML thành DOM
    B->>B: Thực thi sink hợp lệ
```
