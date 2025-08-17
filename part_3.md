# Part 1: Low Stock Alerts API
## Rules
- Low stock threshold varies by product type
- Only alert for products with recent sales activity
- Must handle multiple warehouses per company
- Include supplier information for reordering

## Endpoint Specification 
### Method: GET
### Path: /api/companies/{company_id}/alerts/low-stock
### Response Format:

```json
{
  "alerts": [
    {
      "product_id": 123,
      "product_name": "Widget A",
      "sku": "WID-001",
      "warehouse_id": 456,
      "warehouse_name": "Main Warehouse",
      "current_stock": 5,
      "threshold": 20,
      "days_until_stockout": 12,
      "supplier": {
        "id": 789,
        "name": "Supplier Corp",
        "contact_email": "orders@supplier.com"
      }
    }
  ],
  "total_alerts": 1
}
```

## Assumptions Made
- Each product has a threshold column in the database to define its low-stock level.
- “Recent sales activity” → we assume we can calculate average daily sales from a sales/orders table.
- If no sales history exists, days_until_stockout will return null.
- Products can have multiple suppliers, but for simplicity, we return the first supplier found.

## Implementation
- Query products across all warehouses of the given company.
- Join inventory, warehouses, and suppliers to fetch stock and contact details.
- Filter products where inventory.quantity < product.threshold.
- Calculate days until stockout using average daily sales.
- Build the response in the specified JSON format.

## Code can be find in part_3.py file.



