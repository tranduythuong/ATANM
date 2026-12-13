```mermaid
flowchart TD
    A[Query parameter html] --> B{Tìm level}
    B --> C[Kiểm tra cookie adminpw]
    C --> D{Cookie khớp level?}
    D -->|Có| E[Chọn level.flag thật]
    D -->|Không| F[Chọn testing token]
    E --> G[Gọi sanitizer của level]
    F --> G
    G --> H[Thay placeholder trong level.html]
    H --> I[Trả HTTP response]
    I --> J[Trình duyệt phân tích HTML]
```
