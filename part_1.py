from flask import request, jsonify
from sqlalchemy.exc import IntegrityError
from decimal import Decimal

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()

    try:
        # Validate Required fields
        required_fields = ['name', 'sku', 'price', 'warehouse_id']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
            
        # SKU must be unique
        if Product.query.filter_by(sku=data['sku']).first():
            return jsonify({'error': 'SKU must be unique'}), 400
        
        # Handle price as Decimal
        price = Decimal(str(data['price']))

        # Create product 
        product = Product(
            name = data['name'],
            sku = data['sku'],
            price = price,
        )

        db.session.add(product)
        db.session.flush()  

        # Create Inventory entry 
        inventory = Inventory(
            product_id = product.id,
            warehouse_id = data['warehouse_id'],
            quantity = data.get('initial_quantity', 0) 
        )

        db.session.add(inventory)

        db.session.commit()

        return jsonify({
            "message": "Product created successfully",
            "product_id": product.id
        }), 201
    
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Database integrity error, please check your input'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500