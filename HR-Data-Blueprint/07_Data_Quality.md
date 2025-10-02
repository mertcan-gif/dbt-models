# Data Quality

## Tests Location: `models/schema.yml`, `macros/generic_test.yml`

### Generic Tests
- `unique_test`: Ensures column values are unique
- `date_order_test`: Validates start dates precede end dates

### Schema Tests
- `unique`, `not_null` on primary keys and important fields

### Custom Macros
- Used for schema naming, null handling, and other logic

*(See schema.yml and macros/ for details)*
