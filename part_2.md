# Part 2: Database Design
## Requirements 
- A company can have many warehouses.
- Products can be stored in different warehouses with different stock levels.
- We need to track inventory changes.
- Suppliers provide products.
- Some products can be bundles (made up of other products).

## Questions to CLarify
- Do bundles allow bundles inside them?
- Should every product always have a supplier?
- Should inventory history also track who made the change?

## Proposed tables
### Companies
- Stores company details.
- A company owns multiple warehouses.
- **Columns:** id,name 

### Warehouses
- Each warehouse belongs to a company.
- Stores products.
- **Columns:** id, company_id, name, location

### Products
- Each product has a unique SKU across the platform.
- Price is stored as decimal.
- Products can be normal or bundles.
- **Columns:** id, name, sku, price, is_bundle

### Inventory History
- Keeps record of inventory changes.
- Useful for audits and reports.
- **Columns:** id, inventory_id, change, reason, created_at

### Suppliers
- Stores supplier information.
- **Columns:** id, name, contact_email

### Supplier Products
- Connects suppliers and products (many-to-many).
- **Columns:** supplier_id, product_id

### Bundles
- Connects bundle products with their components.
- **Columns:** bundle_id, component_id, quantity

## Relationships 
- One company → many warehouses.
- One product → many warehouses (through inventory).
- One supplier → many products (and vice versa).
- A product can include other products (bundle).

## SQL queries to create the table can by found in part_2.sql