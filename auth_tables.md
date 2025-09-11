# Stack de Autenticación

## Tabla `role`

| Campo       | Tipo     | Propiedades               |
|-------------|----------|---------------------------|
| `role_id`   | uuid     | PK                        |
| `role_name` | varchar  | NOT NULL, UNIQUE          |
| `description` | varchar |                           |
| `is_active` | boolean  | DEFAULT true              |
| `created_at`| datetime |                           |
| `updated_at`| datetime |                           |

## Tabla `user`

| Campo         | Tipo     | Propiedades                          |
|---------------|----------|--------------------------------------|
| `user_id`     | uuid     | PK                                   |
| `role_id`     | uuid     | FK → `role.role_id`                  |
| `email`       | varchar  | NOT NULL, UNIQUE                     |
| `email_hash`  | varchar  |                                      |
| `password_hash` | varchar | NOT NULL                            |
| `phone`       | varchar  |                                      |
| `is_active`   | boolean  | DEFAULT true                         |
| `last_login`  | datetime |                                      |
| `created_at`  | datetime |                                      |
| `updated_at`  | datetime |                                      |
| `deleted_at`  | datetime | (nullable, para soft delete opcional) |
