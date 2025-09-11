# Diagrama de Tablas de Autenticación

```mermaid
erDiagram
    ROLE {
        UUID role_id PK
        VARCHAR role_name "UNIQUE"
        VARCHAR description
        BOOLEAN is_active
        DATETIME created_at
        DATETIME updated_at
    }
    USER {
        UUID user_id PK
        UUID role_id FK
        VARCHAR email "UNIQUE"
        VARCHAR email_hash
        VARCHAR password_hash
        VARCHAR phone
        BOOLEAN is_active
        DATETIME last_login
        DATETIME created_at
        DATETIME updated_at
        DATETIME deleted_at
    }
    ROLE ||--o{ USER : "has"
```

