# SalesScope - ER Diagram

```mermaid
erDiagram
  USERS ||--o{ UPLOADS : uploads
  UPLOADS ||--o{ SALES : contains
  UPLOADS ||--o{ REJECTEDROWS : has
  USERS {
    int id PK
    string email
    string name
  }
  UPLOADS {
    int id PK
    int user_id FK
    string filename
    string status
  }
  SALES {
    int id PK
    int upload_id FK
    string product
    float amount
    string date
  }
  REJECTEDROWS {
    int id PK
    int upload_id FK
    string reason
  }