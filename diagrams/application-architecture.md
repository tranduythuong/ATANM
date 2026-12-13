```mermaid
flowchart LR
    User[Người dùng / test script] -->|GET /level/id?html=...| Express
    Express[Express server] --> Cookie[cookie-parser]
    Cookie --> Check{Cookie adminpw khớp level?}
    Check -->|Có| Real[Hiển thị token thật]
    Check -->|Không| Test[Hiển thị testing token]
    Express --> Filter[Level sanitizer]
    Filter --> Template[level.html]
    Template --> Browser[Trình duyệt phân tích HTML]
    Browser --> DOM[DOM và JavaScript]
```
