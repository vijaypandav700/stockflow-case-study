# Database Design Decisions

## Normalization
- Used 3rd Normal Form to reduce redundancy
- Separated entities into logical tables
- Junction tables for many-to-many relationships

## Indexing Strategy
- Indexed all foreign keys for fast joins
- Indexed frequently queried columns (SKU, sale_date)
- Composite index on (product_id, warehouse_id) for inventory lookups

## Data Types
- DECIMAL for prices (avoids floating point errors)
- SERIAL for auto-incrementing IDs
- TIMESTAMP for audit trails
- VARCHAR with appropriate lengths

## Constraints
- UNIQUE on SKU (business requirement)
- UNIQUE on (product_id, warehouse_id) in inventory
- Foreign key relationships with proper cascading
