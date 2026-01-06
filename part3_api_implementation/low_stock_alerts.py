from flask import jsonify, request
from sqlalchemy import func
from datetime import datetime, timedelta

@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def get_low_stock_alerts(company_id):
    # Check authentication
    user = get_current_user()
    if not user:
        return jsonify({"error": "Please log in"}), 401
    
    # Make sure user can access this company
    if user.company_id != company_id:
        return jsonify({"error": "Access denied"}), 403
    
    # Get optional filters
    warehouse_id = request.args.get('warehouse_id', type=int)
    
    # We'll look at sales from last 30 days
    thirty_days_ago = datetime.now() - timedelta(days=30)
    
    try:
        # Step 1: Get all products with their current inventory
        query = db.session.query(
            products.id,
            products.name,
            products.sku,
            products.low_stock_threshold,
            warehouses.id,
            warehouses.name,
            inventory.quantity
        ).join(
            inventory, inventory.product_id == products.id
        ).join(
            warehouses, warehouses.id == inventory.warehouse_id
        ).filter(
            products.company_id == company_id
        )
        
        # Apply warehouse filter if provided
        if warehouse_id:
            query = query.filter(warehouses.id == warehouse_id)
        
        inventory_data = query.all()
        
        # Step 2: Calculate sales velocity for each product
        # (how many units sold per day on average)
        sales_velocity = {}
        for item in inventory_data:
            prod_id = item[0]
            wh_id = item[4]
            
            # Count sales in last 30 days
            total_sold = db.session.query(
                func.sum(sales.quantity)
            ).filter(
                sales.product_id == prod_id,
                sales.warehouse_id == wh_id,
                sales.sale_date >= thirty_days_ago
            ).scalar() or 0
            
            # Calculate average per day
            avg_per_day = total_sold / 30.0
            sales_velocity[(prod_id, wh_id)] = {
                'total_sold': total_sold,
                'avg_per_day': avg_per_day
            }
        
        # Step 3: Get supplier info for products
        supplier_info = {}
        product_ids = [item[0] for item in inventory_data]
        
        suppliers_query = db.session.query(
            product_suppliers.product_id,
            suppliers.id,
            suppliers.name,
            suppliers.contact_email
        ).join(
            suppliers, suppliers.id == product_suppliers.supplier_id
        ).filter(
            product_suppliers.product_id.in_(product_ids),
            product_suppliers.is_preferred == True
        )
        
        for row in suppliers_query:
            supplier_info[row[0]] = {
                'id': row[1],
                'name': row[2],
                'contact_email': row[3]
            }
        
        # Step 4: Generate alerts
        alerts = []
        
        for item in inventory_data:
            prod_id = item[0]
            prod_name = item[1]
            sku = item[2]
            threshold = item[3]
            wh_id = item[4]
            wh_name = item[5]
            current_stock = item[6]
            
            # Check if this product has recent sales
            velocity = sales_velocity.get((prod_id, wh_id))
            if not velocity or velocity['total_sold'] == 0:
                continue  # Skip products with no recent sales
            
            # Check if stock is below threshold
            if current_stock <= threshold:
                avg_daily = velocity['avg_per_day']
                
                # Calculate days until stockout
                if avg_daily > 0:
                    days_left = int(current_stock / avg_daily)
                else:
                    days_left = None
                
                alert = {
                    "product_id": prod_id,
                    "product_name": prod_name,
                    "sku": sku,
                    "warehouse_id": wh_id,
                    "warehouse_name": wh_name,
                    "current_stock": current_stock,
                    "threshold": threshold,
                    "days_until_stockout": days_left,
                    "supplier": supplier_info.get(prod_id)
                }
                
                alerts.append(alert)
        
        # Sort by urgency (products with fewer days left first)
        alerts.sort(key=lambda x: x['days_until_stockout'] if x['days_until_stockout'] else 999)
        
        return jsonify({
            "alerts": alerts,
            "total_alerts": len(alerts)
        }), 200
        
    except Exception as e:
        return jsonify({"error": "Failed to generate alerts"}), 500