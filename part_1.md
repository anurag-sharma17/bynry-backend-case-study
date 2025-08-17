# Part 1: Code Review and Debugging
## Issues Identified 
- No SKU unniqueness check -> duplicate SKUs can be created 
- Product tied to one warehouse -> conflicts with business rule of multiple warehouses per product
- Decimal price hadnling missing -> given that price can be decimal values
- No validation for required fields -> missing keys in request body will crash the API
- No error handling -> database errors can cause exceptions
- Double Commits -> Violates the A of ACID properties 
- No idea about the which fields are optional -> Without knowing about that we dont know what to expect everytime in the request 

## Improvements made 
- Atomic Transactions 
- Added field validation 
- SKU uniqueness enforced 
- Usig Decimal for prices 
- Added Error Handling 
- Added Flexible warehouse handling 
- Assumed initial_quantity can be option field, if not provided intialized to 0

### Updated Code can be find in part_1.py file.