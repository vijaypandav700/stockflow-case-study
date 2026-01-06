# Edge Cases Handled

1. **No recent sales** - Skip those products
2. **Zero sales velocity** - Set days_until_stockout to None
3. **No supplier** - Return null in supplier field
4. **Unauthorized access** - Check user belongs to company
5. **Invalid warehouse filter** - Return 404
6. **Database errors** - Catch and return 500
7. **Empty results** - Return valid empty response