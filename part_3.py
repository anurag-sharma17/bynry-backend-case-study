@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    alerts = []

    # Query products with inventory below threshold
    results = db.session.query(
        Product.id, Product.name, Product.sku,
        Warehouse.id.label("warehouse_id"), Warehouse.name.label("warehouse_name"),
        Inventory.quantity,
        Product.threshold,  # assumption / need to add in the table 
        Supplier.id.label("supplier_id"), Supplier.name.label("supplier_name"), Supplier.contact_email
    ).join(Inventory, Inventory.product_id == Product.id) \
     .join(Warehouse, Warehouse.id == Inventory.warehouse_id) \
     .join(SupplierProducts, SupplierProducts.product_id == Product.id) \
     .join(Supplier, Supplier.id == SupplierProducts.supplier_id) \
     .filter(Warehouse.company_id == company_id) \
     .filter(Inventory.quantity < Product.threshold)

    for r in results:
        avg_daily_sales = 2  # assumption we need to calculate this based on sales data
        days_until_stockout = (
            r.quantity // avg_daily_sales if avg_daily_sales > 0 else None
        )

        alerts.append({
            "product_id": r.id,
            "product_name": r.name,
            "sku": r.sku,
            "warehouse_id": r.warehouse_id,
            "warehouse_name": r.warehouse_name,
            "current_stock": r.quantity,
            "threshold": r.threshold,
            "days_until_stockout": days_until_stockout,
            "supplier": {
                "id": r.supplier_id,
                "name": r.supplier_name,
                "contact_email": r.contact_email
            }
        })

    return jsonify({"alerts": alerts, "total_alerts": len(alerts)})
