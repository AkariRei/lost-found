# PostgreSQL ER диаграммасы

```mermaid
erDiagram
    USERS ||--o{ ITEMS : "жариялайды"
    USERS ||--o{ CLAIMS : "жібереді"
    ITEMS ||--o{ CLAIMS : "қабылдайды"
    DROPOFF_POINTS |o--o{ ITEMS : "тапсыру орны"
    USERS ||--o{ REPORTS : "шағым жібереді"
    USERS |o--o{ REPORTS : "шағымды қарайды"
    ITEMS |o--o{ REPORTS : "шағым түскен жазба"

    USERS {
        int id PK
        string name
        string email UK
        string password_hash
        string role
    }
    ITEMS {
        int id PK
        int author_id FK
        string title
        text description
        string kind
        string category
        string location
        date event_date
        string status
        string image_key
        int dropoff_point_id FK
        datetime hidden_at
        datetime created_at
    }
    CLAIMS {
        int id PK
        int item_id FK
        int requester_id FK
        text message
        string status
        datetime created_at
    }
    DROPOFF_POINTS {
        int id PK
        string code UK
        string location
        jsonb name
        jsonb directions
        jsonb hours
        boolean is_demo
    }
    REPORTS {
        int id PK
        int item_id FK
        int reporter_id FK
        string reason
        text details
        string status
        int reviewed_by FK
        datetime reviewed_at
        datetime created_at
    }
```

- `items.author_id` және `claims.requester_id` → `users.id`.
- `items.dropoff_point_id` → `dropoff_points.id`. Бұл міндетті емес өріс тек `found` хабарландыруына беріледі. Қабылдау нүктесі өшсе, бұл сілтеме босатылады.
- `items.location` зат жоғалған немесе табылған жерді, ал `dropoff_points.location` қабылдау орны орналасқан ғимаратты көрсетеді. Атау, бағыт және жұмыс уақытының үш тілдегі нұсқасы `jsonb` өрістерінде сақталады.
- `claims.item_id` → `items.id`. Автор хабарландыруды өшіргенде қатысты өтініштер де өшіріледі.
- `items.status` — `open` немесе `returned`. `claims.status` — `pending`, `accepted` немесе `rejected`.
- Бір затқа бір ғана `accepted` өтініш рұқсат. Бір өтініш беруші мен зат жұбына бір ғана `pending` өтініш рұқсат.
- `users.role` рөлді, ал `items.hidden_at` хабарландырудың жасырылған уақытын сақтайды.
- `reports.reporter_id` шағым жіберген пайдаланушыны, ал `reports.reviewed_by` шешім қабылдаған әкімшіні көрсетеді. Хабарландыру өшірілсе, `reports.item_id` босатылады, шағым тарихы сақталады.
- Бір пайдаланушы мен хабарландыру жұбына бір ғана `pending` шағым рұқсат. Шешім қабылданғанда күйі `dismissed` немесе `hidden` болады.
