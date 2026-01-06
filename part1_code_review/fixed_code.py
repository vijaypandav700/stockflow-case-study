"""
Fixed Code - Product Creation Endpoint
All issues from original code have been addressed.
"""

from flask import request, jsonify
from sqlalchemy.exc import IntegrityError
from decimal import Decimal

@app.route('/api/products', methods=['POST'])
def create_product():
    """
    Create a new product with initial inventory.
    
    Fixes:
    - Added authentication
    - Input validation
    - SKU uniqueness check
    - Single transaction (using flush)
    - Proper error handling
    - Warehouse validation
    """
    
    # Authentication check
    current_user = get_current_user()
    if not current_user:
        return jsonify({"error": "Please log in first"}), 401
    
    # Validate JSON input
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    # Check required fields
    required = ['name', 'sku', 'price', 'warehouse_id', 'initial_quantity']
    missing = [f for f in required if f not in data]
    
    if missing:
        return jsonify({"error": "Missing fields", "missing": missing}), 400
    
    # Validate data types and values
    try:
        name = data['name'].strip()
        sku = data['sku'].strip().upper()
        price = Decimal(str(data['price']))
        warehouse_id = int(data['warehouse_id'])
        quantity = int(data['initial_quantity'])
    except (ValueError, AttributeError):
        return jsonify({"error": "Invalid data format"}), 400
    
    # Business validation
    if not name:
        return jsonify({"error": "Product name cannot be empty"}), 400
    if price < 0:
        return jsonify({"error": "Price cannot be negative"}), 400
    if quantity < 0:
        return jsonify({"error": "Quantity cannot be negative"}), 400
    
    # Verify warehouse exists and user has access
    warehouse = Warehouse.query.filter_by(
        id=warehouse_id,
        company_id=current_user.company_id
    ).first()
    
    if not warehouse:
        return jsonify({"error": "Warehouse not found"}), 404
    
    # Check SKU uniqueness
    if Product.query.filter_by(sku=sku).first():
        return jsonify({"error": f"SKU {sku} already exists"}), 409
    
    # Create product and inventory in single transaction
    try:
        product = Product(
            name=name,
            sku=sku,
            price=price,
            company_id=current_user.company_id
        )
        
        db.session.add(product)
        db.session.flush()  # Get product.id without committing
        
        inventory = Inventory(
            product_id=product.id,
            warehouse_id=warehouse_id,
            quantity=quantity
        )
        
        db.session.add(inventory)
        db.session.commit()  # Commit both together
        
        return jsonify({
            "message": "Product created successfully",
            "product_id": product.id
        }), 201
        
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Database error"}), 500
    except Exception:
        db.session.rollback()
        return jsonify({"error": "Something went wrong"}), 500