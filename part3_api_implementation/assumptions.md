# Assumptions Made

## Business Logic
- "Recent sales activity" = last 30 days
- Low stock threshold is per product (not per warehouse)
- Sales velocity calculated as: total_sold / 30 days
- Use preferred supplier if available
- Each warehouse gets separate alerts

## Technical
- Database tables exist as designed in Part 2
- Authentication middleware provides get_current_user()
- PostgreSQL database
- Flask + SQLAlchemy ORM
- All timestamps in UTC

## API Behavior
- Returns 200 with empty array if no alerts
- Sorts by urgency (days until stockout)
- Filters products with zero recent sales
- Includes supplier info when available